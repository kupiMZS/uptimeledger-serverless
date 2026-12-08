# M03 — AWS Core Infrastructure

> **Status:** Technical acceptance passed; GitHub integration pending
>
> **Current execution mode:** LOCAL
>
> **AWS deployment:** Not authorized or executed
>
> **Previous baseline:** M02, main commit `9c011bb`

## 1. Purpose

Define and implement a reproducible, disposable
AWS infrastructure foundation for UptimeLedger.

The first phase is entirely local: requirements,
architecture, security, cost review and test planning.

Cloud resources must not be created until the
deployment gate has been explicitly satisfied.

## 2. Proposed M03 Resource Scope

| Resource | Planned purpose |
|---|---|
| EventBridge custom bus | Receive future monitoring events |
| SQS processing queue | Buffer future processing requests |
| SQS dead-letter queue | Receive messages after failed processing |
| DynamoDB state table | Store future per-monitor incident state |

The resources will be provisioned by one
CloudFormation stack if the deployment gate passes.

No Lambda, scheduler, event rule, recurring task,
SNS topic or notification workflow is included.

## 3. Development Boundary

M03 will first produce an offline-tested
CloudFormation template.

After a separate security, billing and account review,
a controlled sandbox deployment may be performed.

Real cloud verification and teardown evidence are
required before claiming live infrastructure acceptance.

## 4. Planned Architecture

~~~mermaid
flowchart TD
    STACK["CloudFormation Stack"] --> BUS["EventBridge Bus"]
    STACK --> Q["SQS Processing Queue"]
    STACK --> DLQ["SQS DLQ"]
    STACK --> DB["DynamoDB State Table"]
    Q -->|"Redrive after failed receives"| DLQ
    BUS -. "Future M04 rule" .-> Q
    Q -. "Future M04 consumer" .-> DB
~~~

Dotted connections represent future functionality.

## 5. Documentation

- [Software Requirements](../../requirements/SRS.md)
- [Requirements Traceability](../../requirements/RTM.md)
- [Architecture and Design](DESIGN.md)
- [Learning Guide](LEARNING_GUIDE.md)
- [STLC Test Plan](TEST_PLAN.md)
- [Security Review](SECURITY_REVIEW.md)
- [Cost Review](COST_REVIEW.md)
- [Deployment Gate](DEPLOYMENT_GATE.md)

Implementation and actual test reports will be
added when the corresponding work has been performed.

- [Implementation](IMPLEMENTATION.md)
- [Test Report](TEST_REPORT.md)

## 6. Acceptance Conditions

- CloudFormation resources match approved scope.
- No unnecessary recurring workloads are deployed.
- Security and encryption requirements are checked.
- Offline validation and regression testing pass.
- Deployment occurs only after documented approval.
- Cloud resource observations use real AWS output.
- The complete stack can be torn down.
- Residual resource checks are recorded.
- Cost limitations and findings are documented.
- SQA, RTM, learning and completion records are finished.
- The final milestone PR is reviewed and merged.

## 7. Current Progress

| Phase | Status |
|---|---|
| Requirements | In progress |
| Architecture | In progress |
| STLC design | In progress |
| Security and cost planning | In progress |
| CloudFormation implementation | Locally verified |
| Offline automated verification | 15 M03 and 96 regression tests passed |
| AWS deployment | Not started |
| Teardown verification | Not started |
| Final milestone acceptance | Not started |

## 8. Completion Decision

**NOT COMPLETED.**

No AWS deployment results are claimed.

## Final Lifecycle Outcome

The approved M03 infrastructure was deployed,
inspected and removed on 2026-12-09.

All four resources reached CREATE_COMPLETE.
Live configuration verification passed 19/19 checks.
Teardown reached DELETE_COMPLETE and independent
residual-resource verification passed 5/5 checks.

Final local regression passed 96/96 tests.

Actual AWS charges remain unmeasured.

Earlier pending decisions and verification limitations
are preserved as historical records.

See [final live lifecycle evidence](evidence/LIVE_LIFECYCLE_VERIFICATION.md)
for results, timings and remaining limitations.

Technical acceptance passed. GitHub integration
remains pending.
