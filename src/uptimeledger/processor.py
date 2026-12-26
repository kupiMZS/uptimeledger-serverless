"""Asynchronous observation processing for UptimeLedger M04."""

import json
import logging
from typing import Protocol

from uptimeledger.incident import (
    Disposition,
    IncidentError,
    IncidentState,
    Observation,
    TransitionResult,
    initial_state,
    transition,
    validate_observation,
)

EVENT_SOURCE = "uptimeledger.monitoring"
DETAIL_TYPE = "HealthObservation"

logger = logging.getLogger(__name__)


class ConcurrentUpdateError(RuntimeError):
    """Persisted state changed during observation processing."""


class StateStoreError(RuntimeError):
    """State persistence operation failed."""


class StateStore(Protocol):
    """Persistence contract for monitor incident state."""

    def load(self, monitor_id: str) -> IncidentState | None:
        """Load the current persisted state."""
        ...

    def compare_and_set(
        self,
        state: IncidentState,
        *,
        expected_sequence: int | None,
    ) -> bool:
        """Save state only if the expected sequence still matches."""
        ...


def parse_observation(body: str) -> Observation:
    """Decode an EventBridge event delivered through SQS."""

    if not isinstance(body, str):
        raise IncidentError("Message body must be a string")

    try:
        envelope = json.loads(body)
    except (ValueError, RecursionError) as exc:
        raise IncidentError("Invalid message JSON") from exc

    if not isinstance(envelope, dict):
        raise IncidentError("Expected an event object")

    if envelope.get("source") != EVENT_SOURCE:
        raise IncidentError("Unexpected event source")

    if envelope.get("detail-type") != DETAIL_TYPE:
        raise IncidentError("Unexpected detail type")

    detail = envelope.get("detail")

    if not isinstance(detail, dict):
        raise IncidentError("Expected an observation object")

    try:
        observation = Observation(**detail)
    except TypeError as exc:
        raise IncidentError("Invalid observation fields") from exc

    validate_observation(observation)

    return observation


def process_observation(
    observation: Observation,
    store: StateStore,
) -> TransitionResult:
    """Apply an observation without overwriting newer state."""

    validate_observation(observation)

    current = store.load(observation.monitor_id)

    expected_sequence = None if current is None else current.last_sequence

    state = initial_state(observation.monitor_id) if current is None else current

    result = transition(state, observation)

    if result.disposition is not Disposition.APPLIED:
        return result

    saved = store.compare_and_set(
        result.state,
        expected_sequence=expected_sequence,
    )

    if not saved:
        raise ConcurrentUpdateError("State changed during processing")

    return result


def process_batch(
    event: dict,
    store: StateStore,
) -> dict:
    """Process a standard SQS batch with individual failure reporting."""

    records = event.get("Records")

    if not isinstance(records, list):
        raise IncidentError("Invalid SQS batch")

    message_ids = set()

    for record in records:
        if not isinstance(record, dict):
            raise IncidentError("Invalid SQS record")

        message_id = record.get("messageId")

        if not isinstance(message_id, str) or not message_id:
            raise IncidentError("Missing SQS message identifier")

        if message_id in message_ids:
            raise IncidentError("Duplicate SQS message identifier")

        message_ids.add(message_id)

    failures = []

    for record in records:
        try:
            observation = parse_observation(record.get("body"))
            process_observation(observation, store)

        except (IncidentError, ConcurrentUpdateError, StateStoreError) as exc:
            logger.warning(
                "Observation processing failed: %s",
                type(exc).__name__,
            )

            failures.append({"itemIdentifier": record["messageId"]})

    return {"batchItemFailures": failures}
