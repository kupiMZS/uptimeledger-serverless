# 📖 M02 — Incident Intelligence Learning Guide

> **Level:** Beginner to Intermediate
>
> **Topic:** Finite state machines, event processing and idempotency
>
> **Status:** Implementation verified locally — source walkthrough included

## 1. What Are We Building?

In M01, UptimeLedger learned how to perform a single
HTTP health check.

For example:

- HTTP 200: Healthy
- HTTP 503: Unhealthy
- Timeout: Unhealthy

But one unhealthy check does not always mean an outage.

M02 will analyze consecutive observations to determine
whether a service is failing or recovering.

## 2. What Is a Finite State Machine?

A finite state machine is a system that can exist
in one of several predefined states.

Its state changes according to input and transition rules.

UptimeLedger will use four incident states:

| State | Meaning |
|---|---|
| UP | Service considered operational |
| SUSPECT | Failure detected, outage not confirmed |
| DOWN | Confirmed outage |
| RECOVERING | Recovery started, not yet confirmed |

### State Diagram

~~~mermaid
stateDiagram-v2
    [*] --> UP
    UP --> SUSPECT: First failure
    SUSPECT --> SUSPECT: Second failure
    SUSPECT --> DOWN: Third failure
    SUSPECT --> UP: Success
    DOWN --> RECOVERING: First success
    RECOVERING --> UP: Second success
    RECOVERING --> DOWN: Failure
~~~

## 3. Understanding Failure Thresholds

The planned failure threshold is three consecutive
unhealthy observations.

| Check | Result | New state |
|---|---|---|
| 1 | Unhealthy | SUSPECT |
| 2 | Unhealthy | SUSPECT |
| 3 | Unhealthy | DOWN |

Only the third consecutive failure confirms an outage.

At that point, the engine emits an OPEN signal.

This signal represents an incident decision,
not an actual email or SNS notification.

## 4. Understanding Recovery Thresholds

The planned recovery threshold is two consecutive
healthy observations.

Starting from DOWN:

| Check | Result | New state |
|---|---|---|
| 4 | Healthy | RECOVERING |
| 5 | Healthy | UP |

The second success emits a RESOLVED signal.

## 5. Interrupted Recovery

What happens if the service fails again during recovery?

~~~mermaid
flowchart TD
    A["DOWN"] --> B["Healthy observation"]
    B --> C["RECOVERING"]
    C --> D{"Next observation"}
    D -->|Healthy| E["UP + RESOLVED"]
    D -->|Unhealthy| F["DOWN, same incident"]
~~~

The original incident remains active.

A new OPEN signal must not be emitted merely
because recovery was interrupted.

## 6. What Is an Observation Event?

An event is a structured record describing something
that happened.

Example of the planned M02 observation contract:

~~~json
{
  "schema_version": 1,
  "monitor_id": "demo-api",
  "event_id": "event-001",
  "sequence": 1,
  "checked_at": "2026-12-01T12:00:00Z",
  "status": "unhealthy",
  "http_status": 503,
  "latency_ms": 25.0,
  "error_type": null
}
~~~

This is an illustrative event, not recorded M02 output.

The schema version identifies the contract.

The monitor ID identifies the monitored service.

The event ID identifies the logical observation.

The sequence number identifies observation order.

The timestamp records when the observation occurred.

## 7. What Is Idempotency?

Idempotency means repeating the same operation does
not create unintended additional effects.

Suppose the third failure confirms an outage.

The engine emits OPEN.

If the same event is delivered again, another OPEN
must not be emitted.

~~~mermaid
sequenceDiagram
    participant Q as Event Source
    participant E as Incident Engine
    Q->>E: Event 3
    E-->>Q: DOWN + OPEN
    Q->>E: Retry Event 3
    E-->>Q: Duplicate, no new signal
~~~

Local idempotency is different from guaranteeing
exactly-once delivery across cloud infrastructure.

## 8. What Is Event Ordering?

Imagine three monitoring observations:

    Sequence 1
    Sequence 2
    Sequence 3

If Sequence 3 arrives before Sequence 2, the engine
must not silently treat the observations as consecutive.

M02 will distinguish:

| Situation | Planned action |
|---|---|
| Expected next sequence | Process |
| Same sequence and same event ID | Ignore duplicate |
| Older sequence | Mark stale |
| Same sequence but different event ID | Reject conflict |
| Missing sequence | Reject gap for reconciliation |

This protects the incident counters from incorrect updates.

## 9. What Is a Pure Function?

A pure function produces an output from its inputs
without changing external systems.

Conceptually:

    transition(previous_state, observation)
        -> transition_result

The same input must produce the same output.

The incident engine should not directly call:

- HTTP APIs
- AWS services
- Databases
- System clocks
- File systems

This separation makes automated testing easier.

## 10. M01 and M02 Integration

~~~mermaid
flowchart LR
    A["M01 HTTP Checker"] --> B["CheckResult"]
    B --> C["M02 Observation Adapter"]
    C --> D["Incident Engine"]
    D --> E["Updated State"]
    D --> F["OPEN / RESOLVED Signals"]
~~~

M01 already provides the health status, HTTP status,
timestamp, latency, error type and monitor ID.

M02 will add event identity, sequence information,
incident state and transition decisions.

## 11. Python Concepts We Will Learn

| Concept | Purpose |
|---|---|
| Dataclass | Represent events and states |
| Enum | Represent incident phases |
| Type hints | Clarify data contracts |
| Pure functions | Ensure deterministic transitions |
| Exception handling | Reject invalid events |
| Immutability | Avoid unintended state mutation |
| pytest | Verify expected behavior |
| Parameterized tests | Test many transition scenarios |

## 12. Interview Questions

### Why not alert immediately after one failure?

Because short-lived failures may not represent a
sustained service outage.

### Why use four states instead of two?

Four states distinguish confirmed conditions from
suspected failure and incomplete recovery.

### What is the role of sequence numbers?

They identify missing, repeated and out-of-order events.

### Why do event IDs need to remain stable across retries?

So the same logical event can be recognized when
it is delivered more than once.

### Why use a pure transition function?

It makes state processing reproducible, testable
and easier to integrate with cloud services.

## 13. Planned Learning Outcomes

After M02 implementation, we should be able to explain:

- Finite state machines
- Consecutive failure and success thresholds
- Incident opening and recovery
- Event contracts
- Sequence validation
- Idempotency
- Deterministic processing
- Unit and integration testing

Source examples appear in Section 15; recorded results are available in TEST_REPORT.md.

## 14. Related Documentation

- [M02 Overview](README.md)
- [Detailed Design](DESIGN.md)
- [STLC Test Plan](TEST_PLAN.md)
- [Software Requirements](../../requirements/SRS.md)

M02 implementation and local testing are complete; final PR review is pending.

---

## 15. Source Code Walkthrough

This section explains the implemented Python source:

- `src/uptimeledger/incident.py`
- `tests/unit/test_incident.py`
- `tests/integration/test_incident_pipeline.py`

### 15.1 Why Use StrEnum?

The incident phase is represented by `Phase(StrEnum)`.

A Python enumeration restricts state names to
specific defined values.

This avoids arbitrary state strings such as
"almost-down" or "maybe-up".

### 15.2 Why Use Frozen Dataclasses?

Observation, IncidentState, IncidentSignal and
TransitionResult use frozen dataclasses.

A frozen dataclass prevents normal field reassignment.

This is useful because the transition engine should
return a new state rather than unexpectedly modifying
an existing state object.

### 15.3 Understanding Input Validation

The engine validates the observation before applying
any state transition.

For example, Python considers booleans a subclass
of integers.

This means that a normal isinstance check could
accidentally accept True as a sequence number.

The implementation instead checks the exact type.

~~~python
if type(event.sequence) is not int or event.sequence < 1:
    raise IncidentError("sequence must be a positive integer")
~~~

This correctly rejects True, floating-point values
and nonpositive sequence numbers.

### 15.4 Understanding Latency Validation

The engine checks that latency is finite
and nonnegative.

`math.isfinite()` rejects infinity and NaN.

NaN means Not a Number and can appear after
some invalid numerical operations.

A monitoring record should not silently accept
such values.

### 15.5 Understanding Sequence Comparison

The transition function compares the incoming
sequence number with the previous accepted one.

An older sequence returns STALE.

An identical sequence with the latest accepted
event identity returns DUPLICATE.

A sequence gap raises SequenceGapError.

The next expected sequence is processed normally.

### 15.6 Understanding the Failure Threshold

The first unhealthy event changes UP to SUSPECT.

Another consecutive unhealthy event increases
the failure streak to two.

A third consecutive failure changes the state
to DOWN and creates an OPEN signal.

Further failures do not create another OPEN signal.

### 15.7 Understanding the Recovery Threshold

When the monitor is DOWN, a healthy observation
changes the state to RECOVERING.

Another consecutive healthy observation changes
the state to UP and emits RESOLVED.

The active incident identifier is cleared
only after confirmed recovery.

### 15.8 What Does dataclasses.replace Do?

The engine uses `replace()` to construct a new
IncidentState using updated field values.

This means the previous state remains available
for comparison and testing.

### 15.9 How M01 Integrates with M02

`from_check_result()` takes a real M01 CheckResult
and adds caller-provided event identity and sequence.

M01 remains responsible for checking HTTP health.

M02 becomes responsible for determining incident state.

Separating these responsibilities makes both
modules easier to test independently.

### 15.10 How the Tests Verify the Engine

The 28 planned test groups verify the design's
state transitions, validation rules and ordering.

Parameterized tests execute several inputs against
the same expected behavior.

The recorded M02 run contains:

- 55 unit test executions
- 1 integration test execution
- 56 total passing executions

The full regression run contains 81 passing tests.

These numbers refer to recorded executions,
not a measured code-coverage percentage.

## 16. Reproducing M02 Verification

From the repository root, run:

    uv run pytest -v tests/unit/test_incident.py
    uv run pytest -v tests/integration/test_incident_pipeline.py
    uv run pytest -q
    uv run ruff check .
    uv run ruff format --check .

See [TEST_REPORT.md](TEST_REPORT.md) for the
actual saved execution results.

## 17. What M02 Does Not Yet Teach Through Deployment

M02 has not deployed its state engine to AWS.

DynamoDB persistence, distributed concurrency,
message delivery and replay handling remain
future implementation subjects.
