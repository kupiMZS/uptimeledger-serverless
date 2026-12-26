"""Unit tests for asynchronous observation processing."""

import json
from dataclasses import asdict

import pytest

from uptimeledger.incident import (
    Disposition,
    IncidentError,
    IncidentState,
    Observation,
    Phase,
    SequenceConflictError,
    SequenceGapError,
    SignalKind,
)
from uptimeledger.processor import (
    DETAIL_TYPE,
    EVENT_SOURCE,
    ConcurrentUpdateError,
    parse_observation,
    process_batch,
    process_observation,
)


class MemoryStore:
    """In-memory implementation of the state persistence contract."""

    def __init__(self):
        self.states = {}
        self.writes = 0

    def load(self, monitor_id):
        return self.states.get(monitor_id)

    def compare_and_set(
        self,
        state: IncidentState,
        *,
        expected_sequence: int | None,
    ) -> bool:
        current = self.load(state.monitor_id)

        actual = None if current is None else current.last_sequence

        if actual != expected_sequence:
            return False

        self.states[state.monitor_id] = state
        self.writes += 1

        return True


class ConflictingStore(MemoryStore):
    """Simulate a rejected conditional write."""

    def compare_and_set(self, state, *, expected_sequence):
        return False


def observation(
    sequence=1,
    healthy=False,
    monitor_id="demo-api",
    event_id=None,
):
    return Observation(
        schema_version=1,
        monitor_id=monitor_id,
        event_id=event_id or f"event-{sequence}",
        sequence=sequence,
        checked_at="2026-12-12T10:00:00Z",
        status="healthy" if healthy else "unhealthy",
        http_status=200 if healthy else 503,
        latency_ms=12.5,
        error_type=None,
    )


def envelope(event):
    return {
        "source": EVENT_SOURCE,
        "detail-type": DETAIL_TYPE,
        "detail": asdict(event),
    }


def record(message_id, event):
    return {
        "messageId": message_id,
        "body": json.dumps(envelope(event)),
    }


def test_valid_event_parsing():
    event = observation()

    assert parse_observation(json.dumps(envelope(event))) == event


@pytest.mark.parametrize("body", ["", "{", "null", "[]", "{}"])
def test_invalid_event_json(body):
    with pytest.raises(IncidentError):
        parse_observation(body)


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("source", "unknown"),
        ("detail-type", "UnexpectedEvent"),
        ("detail", None),
        ("detail", {}),
    ],
)
def test_invalid_event_envelope(key, value):
    event = envelope(observation())
    event[key] = value

    with pytest.raises(IncidentError):
        parse_observation(json.dumps(event))


def test_unsupported_schema_version():
    event = envelope(observation())
    event["detail"]["schema_version"] = 2

    with pytest.raises(IncidentError):
        parse_observation(json.dumps(event))


def test_initial_state_persistence():
    store = MemoryStore()

    result = process_observation(observation(), store)

    assert result.disposition is Disposition.APPLIED
    assert store.load("demo-api").phase is Phase.SUSPECT
    assert store.writes == 1


def test_duplicate_does_not_write_again():
    store = MemoryStore()
    event = observation()

    process_observation(event, store)
    result = process_observation(event, store)

    assert result.disposition is Disposition.DUPLICATE
    assert store.writes == 1


def test_stale_observation_does_not_overwrite_state():
    store = MemoryStore()

    process_observation(observation(1), store)
    process_observation(observation(2), store)

    result = process_observation(observation(1), store)

    assert result.disposition is Disposition.STALE
    assert store.load("demo-api").last_sequence == 2
    assert store.writes == 2


def test_sequence_gap_rejected():
    store = MemoryStore()

    with pytest.raises(SequenceGapError):
        process_observation(observation(3), store)

    assert store.writes == 0


def test_sequence_conflict_rejected():
    store = MemoryStore()

    process_observation(observation(), store)

    with pytest.raises(SequenceConflictError):
        process_observation(
            observation(event_id="conflicting-event"),
            store,
        )

    assert store.writes == 1


def test_conditional_write_conflict():
    store = ConflictingStore()

    with pytest.raises(ConcurrentUpdateError):
        process_observation(observation(), store)

    assert store.writes == 0


def test_incident_open_and_recovery():
    store = MemoryStore()

    results = [
        process_observation(
            observation(sequence, healthy=sequence >= 4),
            store,
        )
        for sequence in range(1, 6)
    ]

    assert results[2].state.phase is Phase.DOWN
    assert results[2].signals[0].kind is SignalKind.OPEN

    assert results[3].state.phase is Phase.RECOVERING
    assert results[4].state.phase is Phase.UP
    assert results[4].signals[0].kind is SignalKind.RESOLVED

    assert store.load("demo-api").last_sequence == 5


def test_monitor_isolation():
    store = MemoryStore()

    process_observation(observation(monitor_id="api-a"), store)
    process_observation(
        observation(monitor_id="api-b", healthy=True),
        store,
    )

    assert store.load("api-a").phase is Phase.SUSPECT
    assert store.load("api-b").phase is Phase.UP


def test_successful_batch():
    store = MemoryStore()

    result = process_batch(
        {
            "Records": [
                record("message-1", observation(1)),
                record("message-2", observation(2)),
            ]
        },
        store,
    )

    assert result == {"batchItemFailures": []}
    assert store.load("demo-api").last_sequence == 2


def test_partial_batch_failure():
    store = MemoryStore()

    result = process_batch(
        {
            "Records": [
                {"messageId": "invalid", "body": "bad JSON"},
                record("valid", observation()),
            ]
        },
        store,
    )

    assert result == {"batchItemFailures": [{"itemIdentifier": "invalid"}]}

    assert store.writes == 1


def test_out_of_order_batch():
    store = MemoryStore()

    result = process_batch(
        {
            "Records": [
                record("second", observation(2)),
                record("first", observation(1)),
            ]
        },
        store,
    )

    assert result == {"batchItemFailures": [{"itemIdentifier": "second"}]}

    retry = process_batch(
        {"Records": [record("second", observation(2))]},
        store,
    )

    assert retry == {"batchItemFailures": []}
    assert store.load("demo-api").last_sequence == 2


def test_concurrent_failure_reported():
    result = process_batch(
        {"Records": [record("retry", observation())]},
        ConflictingStore(),
    )

    assert result == {"batchItemFailures": [{"itemIdentifier": "retry"}]}


def test_invalid_batch_rejected_before_writes():
    store = MemoryStore()

    with pytest.raises(IncidentError):
        process_batch(
            {
                "Records": [
                    record("valid", observation()),
                    {"body": "missing message identifier"},
                ]
            },
            store,
        )

    assert store.writes == 0
