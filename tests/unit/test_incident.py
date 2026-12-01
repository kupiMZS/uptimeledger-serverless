"""M02 verification: planned scenarios TC-M2-01 through TC-M2-28."""

from dataclasses import replace

import pytest

from uptimeledger.checker import CheckResult
from uptimeledger.incident import (
    Disposition,
    IncidentError,
    Observation,
    Phase,
    SequenceConflictError,
    SequenceGapError,
    SignalKind,
    from_check_result,
    initial_state,
    transition,
)

STAMP = "2026-12-01T12:00:00Z"


def event(n, healthy=False, monitor="demo-api", event_id=None, **changes):
    """Build a controlled observation for testing."""
    result = Observation(
        schema_version=1,
        monitor_id=monitor,
        event_id=f"event-{n}" if event_id is None else event_id,
        sequence=n,
        checked_at=STAMP,
        status="healthy" if healthy else "unhealthy",
        http_status=200 if healthy else 503,
        latency_ms=12.0,
        error_type=None,
    )
    return replace(result, **changes)


def run_sequence(*statuses):
    """Process health observations consecutively."""
    state = initial_state("demo-api")
    outcomes = []

    for n, healthy in enumerate(statuses, 1):
        outcome = transition(state, event(n, healthy=healthy))
        outcomes.append(outcome)
        state = outcome.state

    return state, outcomes


def test_tc_m2_01_healthy_in_up():
    state, outcomes = run_sequence(True)
    assert state.phase is Phase.UP
    assert not outcomes[-1].signals


def test_tc_m2_02_first_failure():
    state, _ = run_sequence(False)
    assert (state.phase, state.failure_streak) == (Phase.SUSPECT, 1)


def test_tc_m2_03_second_failure():
    state, _ = run_sequence(False, False)
    assert (state.phase, state.failure_streak) == (Phase.SUSPECT, 2)


def test_tc_m2_04_third_failure():
    state, results = run_sequence(False, False, False)
    assert state.phase is Phase.DOWN
    assert [signal.kind for x in results for signal in x.signals] == [SignalKind.OPEN]


def test_tc_m2_05_success_in_suspect():
    state, _ = run_sequence(False, True)
    assert state.phase is Phase.UP
    assert state.failure_streak == 0


def test_tc_m2_06_failure_in_down():
    state, results = run_sequence(False, False, False, False)
    assert state.phase is Phase.DOWN
    assert not results[-1].signals


def test_tc_m2_07_first_recovery():
    state, results = run_sequence(False, False, False, True)
    assert state.phase is Phase.RECOVERING
    assert not results[-1].signals


def test_tc_m2_08_second_recovery():
    state, results = run_sequence(False, False, False, True, True)
    assert state.phase is Phase.UP
    assert results[-1].signals[0].kind is SignalKind.RESOLVED
    assert state.active_incident_id is None


def test_tc_m2_09_recovery_interruption():
    state, results = run_sequence(False, False, False, True, False)
    assert state.phase is Phase.DOWN
    assert not results[-1].signals
    assert state.active_incident_id == results[2].signals[0].incident_id


def test_tc_m2_10_immediate_duplicate():
    state, _ = run_sequence(False)
    outcome = transition(state, event(1))
    assert outcome.disposition is Disposition.DUPLICATE
    assert outcome.state is state
    assert not outcome.signals


def test_tc_m2_11_conflicting_id():
    state, _ = run_sequence(False)

    with pytest.raises(SequenceConflictError):
        transition(state, event(1, event_id="different"))


def test_tc_m2_12_stale_event():
    state, _ = run_sequence(False, False)
    outcome = transition(state, event(1))
    assert outcome.disposition is Disposition.STALE
    assert outcome.state is state
    assert not outcome.signals


def test_tc_m2_13_sequence_gap():
    state, _ = run_sequence(False)

    with pytest.raises(SequenceGapError):
        transition(state, event(3))


def test_tc_m2_14_wrong_monitor():
    with pytest.raises(IncidentError):
        transition(
            initial_state("demo-api"),
            event(1, monitor="other-api"),
        )


def test_tc_m2_15_monitor_isolation():
    a, _ = run_sequence(False, False, False)

    b = transition(
        initial_state("other-api"),
        event(1, True, monitor="other-api"),
    )

    assert a.phase is Phase.DOWN
    assert b.state.phase is Phase.UP
    assert a.monitor_id != b.state.monitor_id


@pytest.mark.parametrize(
    "changes",
    [
        {"monitor_id": ""},
        {"event_id": ""},
        {"event_id": "with space"},
        {"monitor_id": "bad/path"},
    ],
)
def test_tc_m2_16_invalid_ids(changes):
    with pytest.raises(IncidentError):
        transition(initial_state("demo-api"), event(1, **changes))


@pytest.mark.parametrize("n", [0, -1, 1.5, True, "1"])
def test_tc_m2_17_invalid_sequence(n):
    with pytest.raises(IncidentError):
        transition(initial_state("demo-api"), event(1, sequence=n))


@pytest.mark.parametrize(
    "stamp",
    [
        "not a timestamp",
        "2026-12-01T12:00:00",
        "2026-12-01T12:00:00+06:00",
    ],
)
def test_tc_m2_18_bad_timestamp(stamp):
    with pytest.raises(IncidentError):
        transition(
            initial_state("demo-api"),
            event(1, checked_at=stamp),
        )


@pytest.mark.parametrize("status", ["unknown", "UP", "HEALTHY", None])
def test_tc_m2_19_bad_classification(status):
    with pytest.raises(IncidentError):
        transition(initial_state("demo-api"), event(1, status=status))


@pytest.mark.parametrize(
    "changes",
    [
        {"status": "healthy", "http_status": 503},
        {"status": "unhealthy", "http_status": 200},
        {"status": "healthy", "error_type": "timeout"},
        {"http_status": None, "error_type": None},
        {"http_status": 503, "error_type": "network_error"},
        {"error_type": "unexpected"},
    ],
)
def test_tc_m2_20_bad_http_error_combinations(changes):
    with pytest.raises(IncidentError):
        transition(initial_state("demo-api"), event(1, **changes))


@pytest.mark.parametrize(
    "changes",
    [
        {"http_status": 700},
        {"http_status": True},
        {"latency_ms": -1},
        {"latency_ms": float("nan")},
        {"latency_ms": float("inf")},
        {"latency_ms": True},
        {"schema_version": 2},
        {"schema_version": True},
    ],
)
def test_tc_m2_21_bad_numeric_fields(changes):
    with pytest.raises(IncidentError):
        transition(initial_state("demo-api"), event(1, **changes))


def test_tc_m2_22_deterministic():
    previous = initial_state("demo-api")
    assert transition(previous, event(1)) == transition(previous, event(1))


def test_tc_m2_23_m01_adapter():
    result = CheckResult("demo-api", STAMP, "healthy", 200, 1.2, None)

    observation = from_check_result(result, event_id="check-1", sequence=1)

    assert observation.schema_version == 1
    assert observation.event_id == "check-1"
    assert transition(initial_state("demo-api"), observation).state.phase is Phase.UP


def test_tc_m2_24_full_timeline():
    state, outcomes = run_sequence(False, False, False, True, True)

    signals = [signal for outcome in outcomes for signal in outcome.signals]

    assert [signal.kind for signal in signals] == [
        SignalKind.OPEN,
        SignalKind.RESOLVED,
    ]
    assert signals[0].incident_id == signals[1].incident_id
    assert state.phase is Phase.UP


def test_tc_m2_25_interrupted_timeline():
    state, outcomes = run_sequence(False, False, False, True, False, True, True)

    assert state.phase is Phase.UP
    assert [signal.kind for outcome in outcomes for signal in outcome.signals] == [
        SignalKind.OPEN,
        SignalKind.RESOLVED,
    ]


def test_tc_m2_26_stable_incident_id():
    state, outcomes = run_sequence(False, False, False, True, False, True)

    assert state.phase is Phase.RECOVERING
    assert state.active_incident_id == outcomes[2].signals[0].incident_id


def test_tc_m2_27_duplicate_down():
    state, outcomes = run_sequence(False, False, False)
    retry = transition(state, event(3))

    assert retry.disposition is Disposition.DUPLICATE
    assert not retry.signals
    assert len(outcomes[2].signals) == 1


def test_tc_m2_28_first_sequence_gap():
    with pytest.raises(SequenceGapError):
        transition(initial_state("demo-api"), event(2))


def test_tc_m2_extra_error_observation():
    failure = event(1, http_status=None, error_type="timeout")

    assert transition(initial_state("demo-api"), failure).state.phase is Phase.SUSPECT


def test_tc_m2_extra_reused_event_id():
    state, _ = run_sequence(False)

    with pytest.raises(SequenceConflictError):
        transition(state, event(2, event_id="event-1"))


def test_tc_m2_extra_invalid_state():
    invalid = replace(
        initial_state("demo-api"),
        phase=Phase.DOWN,
    )

    with pytest.raises(IncidentError):
        transition(invalid, event(1))
