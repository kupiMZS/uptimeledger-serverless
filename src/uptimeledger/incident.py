"""Pure, local incident-state decisions for UptimeLedger M02."""

import math
import re
from dataclasses import dataclass, replace
from datetime import datetime, timedelta
from enum import StrEnum

from uptimeledger.checker import CheckResult

_ID_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}\Z")


class Phase(StrEnum):
    UP = "UP"
    SUSPECT = "SUSPECT"
    DOWN = "DOWN"
    RECOVERING = "RECOVERING"


class Disposition(StrEnum):
    APPLIED = "applied"
    DUPLICATE = "duplicate"
    STALE = "stale"


class SignalKind(StrEnum):
    OPEN = "OPEN"
    RESOLVED = "RESOLVED"


class IncidentError(ValueError):
    """Base error for invalid observations or state."""


class SequenceConflictError(IncidentError):
    """An event identity conflicts with accepted state."""


class SequenceGapError(IncidentError):
    """A required observation is missing."""


@dataclass(frozen=True)
class Observation:
    schema_version: int
    monitor_id: str
    event_id: str
    sequence: int
    checked_at: str
    status: str
    http_status: int | None
    latency_ms: float
    error_type: str | None


@dataclass(frozen=True)
class IncidentState:
    monitor_id: str
    phase: Phase = Phase.UP
    failure_streak: int = 0
    success_streak: int = 0
    last_sequence: int = 0
    last_event_id: str | None = None
    active_incident_id: str | None = None


@dataclass(frozen=True)
class IncidentSignal:
    kind: SignalKind
    monitor_id: str
    incident_id: str
    source_event_id: str
    sequence: int


@dataclass(frozen=True)
class TransitionResult:
    state: IncidentState
    disposition: Disposition
    signals: tuple[IncidentSignal, ...] = ()


def _check_id(value: object, label: str) -> None:
    if not isinstance(value, str) or _ID_PATTERN.fullmatch(value) is None:
        raise IncidentError(
            f"Invalid {label}: expected 1-128 ASCII letters, digits, . _ or -"
        )


def validate_observation(event: Observation) -> None:
    """Validate the versioned event contract and HTTP consistency."""

    if not isinstance(event, Observation):
        raise IncidentError("Expected Observation")

    if type(event.schema_version) is not int or event.schema_version != 1:
        raise IncidentError("Unsupported schema_version")

    _check_id(event.monitor_id, "monitor_id")
    _check_id(event.event_id, "event_id")

    if type(event.sequence) is not int or event.sequence < 1:
        raise IncidentError("sequence must be a positive integer")

    if not isinstance(event.checked_at, str):
        raise IncidentError("checked_at must be a UTC ISO 8601 string")

    try:
        timestamp = datetime.fromisoformat(event.checked_at)
    except ValueError as exc:
        raise IncidentError("checked_at must be a UTC ISO 8601 string") from exc

    if timestamp.tzinfo is None or timestamp.utcoffset() != timedelta(0):
        raise IncidentError("checked_at must include a UTC timezone")

    if type(event.status) is not str or event.status not in (
        "healthy",
        "unhealthy",
    ):
        raise IncidentError("status must be healthy or unhealthy")

    if event.http_status is not None and (
        type(event.http_status) is not int or not 100 <= event.http_status <= 599
    ):
        raise IncidentError("Invalid HTTP status")

    if (
        type(event.latency_ms) not in (float, int)
        or not math.isfinite(event.latency_ms)
        or event.latency_ms < 0
    ):
        raise IncidentError("latency_ms must be finite and nonnegative")

    if event.error_type not in (None, "timeout", "network_error"):
        raise IncidentError("Unsupported error_type")

    if event.error_type is not None:
        if event.status != "unhealthy" or event.http_status is not None:
            raise IncidentError(
                "Request errors require unhealthy status and no HTTP code"
            )
    elif event.http_status is None:
        raise IncidentError("HTTP response required without an error")
    elif (200 <= event.http_status < 300) != (event.status == "healthy"):
        raise IncidentError("Status disagrees with HTTP response")


def validate_state(state: IncidentState) -> None:
    """Reject an inconsistent or malformed prior incident state."""

    if not isinstance(state, IncidentState):
        raise IncidentError("Expected IncidentState")

    _check_id(state.monitor_id, "state monitor_id")

    if not isinstance(state.phase, Phase):
        raise IncidentError("Invalid incident phase")

    counters = (
        ("failure_streak", state.failure_streak),
        ("success_streak", state.success_streak),
        ("last_sequence", state.last_sequence),
    )

    for label, count in counters:
        if type(count) is not int or count < 0:
            raise IncidentError(f"Invalid {label}")

    if state.last_sequence == 0:
        if state.last_event_id is not None:
            raise IncidentError("Initial state cannot have a last event")
    else:
        _check_id(state.last_event_id, "last_event_id")

    if state.phase == Phase.UP:
        valid = (
            state.failure_streak == 0
            and state.success_streak == 0
            and state.active_incident_id is None
        )
    elif state.phase == Phase.SUSPECT:
        valid = (
            state.failure_streak in (1, 2)
            and state.success_streak == 0
            and state.active_incident_id is None
        )
    elif state.phase == Phase.DOWN:
        valid = (
            state.failure_streak == 3
            and state.success_streak == 0
            and state.active_incident_id is not None
        )
    else:
        valid = (
            state.failure_streak == 3
            and state.success_streak == 1
            and state.active_incident_id is not None
        )

    if not valid:
        raise IncidentError("Inconsistent incident state")

    if state.active_incident_id is not None and (
        not isinstance(state.active_incident_id, str)
        or not state.active_incident_id.startswith(f"{state.monitor_id}/incident/")
    ):
        raise IncidentError("Invalid active incident identity")


def initial_state(monitor_id: str) -> IncidentState:
    """Create a fresh UP state for one monitor."""

    _check_id(monitor_id, "monitor_id")
    return IncidentState(monitor_id=monitor_id)


def from_check_result(
    result: CheckResult,
    *,
    event_id: str,
    sequence: int,
) -> Observation:
    """Add caller-supplied identity and order to an M01 CheckResult."""

    if not isinstance(result, CheckResult):
        raise IncidentError("Expected M01 CheckResult")

    event = Observation(
        schema_version=1,
        monitor_id=result.monitor_id,
        event_id=event_id,
        sequence=sequence,
        checked_at=result.checked_at,
        status=result.status,
        http_status=result.http_status,
        latency_ms=result.latency_ms,
        error_type=result.error_type,
    )

    validate_observation(event)
    return event


def transition(
    state: IncidentState,
    event: Observation,
) -> TransitionResult:
    """Apply an in-order event without external side effects."""

    validate_state(state)
    validate_observation(event)

    if state.monitor_id != event.monitor_id:
        raise IncidentError("Observation belongs to a different monitor")

    if event.sequence < state.last_sequence:
        return TransitionResult(state, Disposition.STALE)

    if event.sequence == state.last_sequence:
        if event.event_id == state.last_event_id:
            return TransitionResult(state, Disposition.DUPLICATE)
        raise SequenceConflictError("Same sequence has a different event_id")

    if event.sequence > state.last_sequence + 1:
        raise SequenceGapError("Missing observation sequence")

    if event.event_id == state.last_event_id:
        raise SequenceConflictError("event_id reused with another sequence")

    phase = state.phase
    failures = state.failure_streak
    successes = state.success_streak
    incident_id = state.active_incident_id
    signals: list[IncidentSignal] = []

    if event.status == "unhealthy":
        if phase == Phase.UP:
            phase = Phase.SUSPECT
            failures = 1
            successes = 0

        elif phase == Phase.SUSPECT:
            failures += 1

            if failures == 3:
                phase = Phase.DOWN
                incident_id = f"{state.monitor_id}/incident/{event.event_id}"
                signals.append(
                    IncidentSignal(
                        SignalKind.OPEN,
                        state.monitor_id,
                        incident_id,
                        event.event_id,
                        event.sequence,
                    )
                )

        else:
            phase = Phase.DOWN
            failures = 3
            successes = 0

    elif phase in (Phase.UP, Phase.SUSPECT):
        phase = Phase.UP
        failures = 0
        successes = 0

    elif phase == Phase.DOWN:
        phase = Phase.RECOVERING
        failures = 3
        successes = 1

    else:
        phase = Phase.UP
        failures = 0
        successes = 0

        signals.append(
            IncidentSignal(
                SignalKind.RESOLVED,
                state.monitor_id,
                incident_id,
                event.event_id,
                event.sequence,
            )
        )
        incident_id = None

    updated = replace(
        state,
        phase=phase,
        failure_streak=failures,
        success_streak=successes,
        last_sequence=event.sequence,
        last_event_id=event.event_id,
        active_incident_id=incident_id,
    )

    validate_state(updated)

    return TransitionResult(
        updated,
        Disposition.APPLIED,
        tuple(signals),
    )
