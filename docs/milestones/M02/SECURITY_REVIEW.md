# M02 — Security and Reliability Review

**Scope:** Local Python incident-state engine
**Assessment:** Design and evidence-based review
**Production security certification:** Not performed

## 1. Security Objective

Prevent invalid, duplicated, stale or conflicting
observations from unintentionally changing incident state.

Keep the core state engine independent of
credentials, cloud resources and network operations.

## 2. Architecture Boundary

~~~mermaid
flowchart TD
    A["Caller-supplied observation"] --> B["Schema validation"]
    B --> C["Monitor and sequence validation"]
    C --> D["Local state transition"]
    D --> E["Updated state and signals"]
    E -.-> F["Future durable storage"]
    E -.-> G["Future notifications"]
~~~

The final two integration points are not implemented.

## 3. Verified Local Controls

| Control | Implementation | Evidence |
|---|---|---|
| Identifier validation | Restricted ASCII identifier pattern | TC-M2-16 |
| Positive integer sequence | Rejects invalid types and values | TC-M2-17 |
| UTC-aware timestamp | Timestamp parsing and UTC offset check | TC-M2-18 |
| Health classification | Rejects unsupported status values | TC-M2-19 |
| Result consistency | Checks HTTP/error combinations | TC-M2-20 |
| Numeric validation | Rejects invalid HTTP codes and latency | TC-M2-21 |
| Monitor isolation | Rejects mismatched monitor IDs | TC-M2-14, 15 |
| Immediate deduplication | No repeated signal on retry | TC-M2-10, 27 |
| Sequence gaps | Rejected before state change | TC-M2-13, 28 |
| State consistency | Validates phase and counter invariants | Supplemental test |

## 4. Important Limitations

### Duplicate payload verification

An event with the latest accepted sequence and
matching event ID is classified as duplicate.

The implementation does not compare the entire
event payload with the originally accepted payload.

Therefore, duplicate identity is not proof of
identical event contents.

### Historical duplicates

The engine retains only the latest event identity.

Older observations are treated as stale based on
sequence, without complete historical event lookup.

### Concurrent state updates

The transition function is deterministic but
does not provide transactional persistence.

Two independent workers could calculate transitions
from the same prior state if a future application
does not implement proper concurrency control.

### Notification delivery

An OPEN or RESOLVED signal is an internal decision.

No actual message delivery is performed in M02.

Exactly-once SNS or other external delivery
has not been established.

### Event ordering

M02 requires contiguous per-monitor sequence numbers.

Reliable sequence assignment, reconciliation and replay
across distributed services remain future work.

## 5. Threat and Risk Register

| Risk | Potential impact | Required future mitigation |
|---|---|---|
| Concurrent state updates | Incorrect incident transitions | Atomic conditional persistence |
| Duplicate event delivery | Repeated external notifications | Durable idempotency and outbox design |
| Missing sequence | Incorrect consecutive counters | Replay and reconciliation |
| Conflicting payload identity | Ambiguous event interpretation | Event payload fingerprint or strict identity policy |
| Lost incident state | Incorrect recovery behavior | Durable state storage and recovery |
| Unauthorized event injection | False incidents | Authentication and authorization at ingestion |

## 6. AWS Security Boundary

M02 does not create or require:

- Lambda functions
- DynamoDB tables
- SQS queues
- SNS topics
- IAM roles
- EventBridge schedules

No live AWS security or billing audit was performed.

The absence of AWS API calls in this local milestone
does not prove that an AWS account has zero charges
from unrelated resources.

## 7. Verification References

- [M02 Test Report](TEST_REPORT.md)
- [Implementation Report](IMPLEMENTATION.md)
- [Incident Timeline](evidence/incident-timeline.json)
- [Defect Log](DEFECT_LOG.md)

## 8. Assessment

The implementation satisfies the documented
local security and reliability checks for tested inputs.

It is not approved for production distributed
event processing without additional controls.
