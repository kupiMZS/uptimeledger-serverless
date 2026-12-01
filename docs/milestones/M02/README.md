# 🧠 M02 — Incident Intelligence & State Machine

> **Status:** Completed — merged via PR #6
>
> **Development mode:** Local Python
>
> **AWS resources:** None required

## 1. Overview

M01 introduced a monitoring engine that determines whether
an HTTP endpoint is healthy during one observation.

M02 interprets a sequence of observations and decide
when an incident should open, remain active, or resolve.

This is the foundation for future alerting and reporting.

## 2. Objectives

- Model four incident states.
- Implement deterministic state transitions.
- Confirm outages after consecutive failures.
- Confirm recovery after consecutive successes.
- Prevent duplicate local incident signals.
- Handle duplicate, stale, conflicting and missing events.
- Maintain independent state for each monitored service.
- Establish structured observation contracts.
- Verify normal and exceptional behavior using pytest.
- Keep all implementation and testing local.

## 3. Implemented State Machine

~~~mermaid
stateDiagram-v2
    [*] --> UP
    UP --> SUSPECT: First failure
    SUSPECT --> SUSPECT: Second failure
    SUSPECT --> DOWN: Third failure
    SUSPECT --> UP: Success
    DOWN --> DOWN: Failure
    DOWN --> RECOVERING: First success
    RECOVERING --> UP: Second success
    RECOVERING --> DOWN: Failure
~~~

### Meaning of each state

| State | Meaning |
|---|---|
| UP | No active incident; service considered healthy |
| SUSPECT | Failures observed, outage not confirmed |
| DOWN | Confirmed outage; incident active |
| RECOVERING | Service responding again; recovery not confirmed |

## 4. Local Architecture and Future Integrations

~~~mermaid
flowchart LR
    A["M01 CheckResult"] --> B["Observation Envelope"]
    B --> C["Validate Event"]
    C --> D["Incident Engine"]
    D --> E["Updated State"]
    D --> F["Incident Signal"]
    E -. "Future M04" .-> G["DynamoDB Persistence"]
    F -. "Future M05" .-> H["SNS Notifications"]
~~~

The DynamoDB and SNS connections above are future
integration points, not current functionality.

## 5. Milestone Documentation

| Document | Purpose |
|---|---|
| [System Requirements](../../requirements/SRS.md) | Functional and nonfunctional requirements |
| [Detailed Design](DESIGN.md) | Algorithms, state contracts and diagrams |
| [Implementation](IMPLEMENTATION.md) | Actual Python architecture and source explanations |
| [Test Report](TEST_REPORT.md) | Recorded STLC results and evidence |
| [Defect Log](DEFECT_LOG.md) | Findings and corrective actions |
| [Security Review](SECURITY_REVIEW.md) | Threats and limitations |
| [Cost Review](COST_REVIEW.md) | AWS cost scope |
| [Completion Report](COMPLETION_REPORT.md) | Acceptance decision |
| [Learning Guide](LEARNING_GUIDE.md) | Beginner-friendly concepts and examples |
| [Test Plan](TEST_PLAN.md) | Planned STLC scenarios and acceptance criteria |
| [Project RTM](../../requirements/RTM.md) | Requirement-to-test traceability |

Implementation, test evidence, defect and acceptance
records are linked in the table above.

## 6. Development Methodology

~~~mermaid
flowchart TD
    A["Requirements"] --> B["Design"]
    B --> C["Test Planning"]
    C --> D["Implementation"]
    D --> E["Testing"]
    E --> F["SQA Review"]
    F --> G["Documentation and PR"]
    E -->|"Defect discovered"| D
~~~

## 7. Acceptance Criteria

M02 can be accepted only when:

- All four incident states work as specified.
- Failure and recovery thresholds are verified.
- Incidents open and resolve exactly once as intended.
- Duplicate and stale observations cannot repeat signals.
- Conflicting or missing sequences are handled safely.
- Multiple monitors remain isolated.
- All planned automated tests pass.
- Ruff lint and formatting checks pass.
- Actual execution evidence is captured.
- Security and design limitations are documented.
- Completion documents are reviewed and merged.

## 8. Current Progress

| Activity | Status |
|---|---|
| Requirements engineering | Completed |
| Architecture and contracts | Completed |
| STLC planning | Completed |
| Python implementation | Implemented and locally verified |
| Automated test execution | 56 M02 tests passed |
| Evidence collection | Recorded in evidence/ |
| Completion review | Completed — PR #6 merged |

## 9. Boundaries

M02 does not deploy AWS resources.

Event ordering and duplicate handling are modeled
locally. Distributed transactional guarantees and
cloud persistence are future engineering responsibilities.

## 10. Completion Decision

**Completed for the defined local M02 scope.**

Acceptance is supported by recorded local test results,
documentation evidence and merged GitHub PR #6.
