# 🏗️ M02 — Incident Intelligence Design

> **Document status:** Implemented local design; final PR review pending
>
> **Implementation status:** Locally implemented and verified
>
> **Architecture type:** Pure Python state-transition engine

## 1. Design Objective

Create a deterministic incident-processing component
that converts individual HTTP observations into
meaningful incident state transitions.

The engine should be independently testable and later
integrated with AWS without changing its core rules.

## 2. Why Incident Intelligence Is Necessary

An individual API request may fail because of a
temporary network problem or a short service restart.

Immediately declaring an outage would increase
false alerts.

M02 uses consecutive observations to establish
outage and recovery confidence.

## 3. Conceptual Component Architecture

~~~mermaid
flowchart TD
    A["M01 CheckResult"] --> B["Observation Adapter"]
    B --> C["Versioned Observation"]
    C --> D["Contract Validation"]
    D --> E["Sequence Validation"]
    S["Previous Monitor State"] --> E
    E --> F["Transition Engine"]
    F --> G["New Monitor State"]
    F --> H["OPEN / RESOLVED Signals"]
    F --> I["No Signal"]
~~~

The local M02 components are implemented; future cloud integrations remain planned.

No cloud or persistent storage component is
implemented in this milestone.

## 4. Domain Model

### 4.1 Observation

A monitoring observation will contain:

| Field | Planned type | Purpose |
|---|---|---|
| schema_version | Integer | Identify event contract version |
| monitor_id | String | Identify monitored service |
| event_id | String | Stable identity across retries |
| sequence | Positive integer | Per-monitor observation order |
| checked_at | UTC ISO 8601 string | Observation timestamp |
| status | healthy/unhealthy | M01 health classification |
| http_status | Integer or null | HTTP response code |
| latency_ms | Nonnegative finite number | Elapsed time |
| error_type | String or null | Timeout or network error |

Schema version 1 is the initial M02 contract.

Event IDs must remain stable when events are retried.

The caller supplies sequence numbers; the M01 checker
does not generate them.

### 4.2 IncidentState

The persisted logical state will contain:

| Field | Purpose |
|---|---|
| monitor_id | Identifies which monitor owns this state |
| phase | UP, SUSPECT, DOWN or RECOVERING |
| failure_streak | Consecutive failed observations |
| success_streak | Consecutive successful observations |
| last_sequence | Most recently accepted sequence |
| last_event_id | Most recently accepted event identity |
| active_incident_id | ID of active confirmed incident, if any |

Initial state:

- Phase: UP
- Failure streak: 0
- Success streak: 0
- Last sequence: 0
- Last event ID: null
- Active incident ID: null

### 4.3 TransitionResult

The transition result will contain:

- Updated incident state
- Processing disposition: applied, duplicate or stale
- Zero or more incident signals

An incident signal records OPEN or RESOLVED intent.

It is not an actual SNS notification.

## 5. Incident State Machine

~~~mermaid
stateDiagram-v2
    [*] --> UP

    UP --> UP: Healthy
    UP --> SUSPECT: First failure

    SUSPECT --> SUSPECT: Second failure
    SUSPECT --> DOWN: Third failure / OPEN
    SUSPECT --> UP: Healthy

    DOWN --> DOWN: Failure
    DOWN --> RECOVERING: First success

    RECOVERING --> DOWN: Failure
    RECOVERING --> UP: Second success / RESOLVED
~~~

## 6. Transition Rules

| Current state | Observation | Next state | Signal |
|---|---|---|---|
| UP | Healthy | UP | None |
| UP | Unhealthy | SUSPECT | None |
| SUSPECT, streak 1 | Unhealthy | SUSPECT, streak 2 | None |
| SUSPECT, streak 2 | Unhealthy | DOWN | OPEN |
| SUSPECT | Healthy | UP | None |
| DOWN | Unhealthy | DOWN | None |
| DOWN | Healthy | RECOVERING | None |
| RECOVERING | Healthy | UP | RESOLVED |
| RECOVERING | Unhealthy | DOWN | None |

An interrupted recovery does not create a new incident.

The original active incident identifier is preserved
until recovery is confirmed.

## 7. Counter Semantics

### UP

No active incident exists.

The failure and success streak counters are zero.

### SUSPECT

Failure streak is 1 or 2.

A healthy observation resets the streak to zero
and returns the monitor to UP.

### DOWN

An active incident exists.

Failures keep the state DOWN and do not emit
additional OPEN signals.

The failure counter may be capped at 3 because
the exact number of later failures is not needed
to confirm an already-open incident.

### RECOVERING

An active incident still exists.

The first success creates a success streak of 1.

A second success resolves the incident.

A failure resets the success streak, returns DOWN,
and preserves the same active incident.

## 8. Example Incident Timeline

| Sequence | Observation | State after processing | Signal |
|---|---|---|---|
| 1 | Unhealthy | SUSPECT | None |
| 2 | Unhealthy | SUSPECT | None |
| 3 | Unhealthy | DOWN | OPEN |
| 4 | Healthy | RECOVERING | None |
| 5 | Unhealthy | DOWN | None |
| 6 | Healthy | RECOVERING | None |
| 7 | Healthy | UP | RESOLVED |

The OPEN signal is emitted only once.

The RESOLVED signal is emitted after the final success.

## 9. Event Ordering and Idempotency

### 9.1 First observation

A newly initialized monitor expects sequence 1.

### 9.2 Expected next sequence

If the previous accepted sequence is N, the next
new observation must have sequence N + 1.

### 9.3 Immediate duplicate

Same sequence and same event ID as the most recent
accepted event:

- Return unchanged state
- Disposition: duplicate
- No new incident signal

### 9.4 Stale observation

Sequence lower than the last accepted sequence:

- Return unchanged state
- Disposition: stale
- No new incident signal

Older repeated events are considered stale rather
than separately identified as historical duplicates.

### 9.5 Conflicting identity

Same sequence as the latest event but different
event ID:

- Reject with a documented conflict error
- Do not modify state

### 9.6 Sequence gap

Sequence greater than N + 1:

- Reject with a sequence-gap error
- Do not modify state
- Require reconciliation or replay before proceeding

We must not silently treat gaps as consecutive
observations.

## 10. Validation Strategy

~~~mermaid
flowchart TD
    A["Receive Observation"] --> B{"Valid contract?"}
    B -->|No| X["Reject: Validation Error"]
    B -->|Yes| C{"Same monitor?"}
    C -->|No| Y["Reject: Monitor Mismatch"]
    C -->|Yes| D{"Sequence check"}
    D -->|Duplicate| E["Unchanged / No Signal"]
    D -->|Stale| E
    D -->|Conflict| F["Reject: Conflict"]
    D -->|Gap| G["Reject: Gap"]
    D -->|Next sequence| H["Apply State Transition"]
~~~

Validation will reject malformed IDs, unsupported
schema versions, invalid status codes, negative
or non-finite latency, invalid sequences and
timestamps that are not UTC.

A healthy observation must be consistent with
a 2xx response and no error type.

An unhealthy observation must represent a non-2xx
HTTP status or a recognized request error.

## 11. Incident Identity

When SUSPECT becomes DOWN, the third failure's event ID
will be used as the stable source of incident identity.

The incident ID will incorporate the monitor ID
to prevent cross-monitor collisions.

The active ID is reused throughout recovery.

An event retry does not produce another OPEN signal.

## 12. Determinism and Pure Logic

The core engine will be a pure transformation:

    previous_state + observation = transition_result

It must not call:

- HTTP clients
- AWS services
- File systems
- System clocks
- Random-number generators

All required values must be supplied by the caller.

This makes the state machine reproducible and testable.

## 13. M01 Integration Boundary

M01 CheckResult already provides:

- monitor_id
- checked_at
- status
- http_status
- latency_ms
- error_type

The M02 adapter will add:

- schema_version
- event_id
- sequence

The M01 checker itself will remain unchanged.

## 14. Design Decisions

| Decision | Reason |
|---|---|
| Four explicit states | Readable and auditable behavior |
| Three-failure threshold | Reduces transient outage alerts |
| Two-success threshold | Prevents premature resolution |
| Pure Python engine | Easy unit testing |
| Immutable state objects | Reduces unintended mutation |
| Per-monitor sequences | Enables local ordering checks |
| Stable incident identity | Supports future deduplication |
| Local-only milestone | Avoids cloud charges |

## 15. Security and Reliability Considerations

The engine accepts structured event data, so input
validation is essential.

Malformed or contradictory observations must be
rejected before changing state.

Duplicate and stale observations must not emit signals.

Sequence gaps are explicitly surfaced instead
of hidden.

## 16. Future Distributed-System Considerations

Local idempotency does not guarantee exactly-once
notification delivery across AWS services.

Later milestones must evaluate:

- Conditional DynamoDB writes
- Competing Lambda consumers
- EventBridge delivery behavior
- SQS ordering and deduplication
- Durable incident signal publishing
- Crash recovery and event replay

A production sequencing strategy is not yet selected.

The future cloud implementation must not assume
that standard asynchronous queues always preserve
the required per-monitor order.

## 17. Scope and Cost Boundary

This design does not create AWS infrastructure.

No Lambda, SQS, DynamoDB or SNS deployment
is required for M02.

## 18. Design Acceptance

The design will be accepted when implementation
and automated tests confirm the specified transitions,
event contracts, ordering rules, monitor isolation,
and incident signal behavior.

Actual results must be recorded in the M02 test report.
