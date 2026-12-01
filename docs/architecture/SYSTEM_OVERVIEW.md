# 🏗️ UptimeLedger — System Architecture

## 1. Purpose

UptimeLedger is designed to monitor API availability,
detect sustained outages and preserve reliability evidence.

The system is being developed incrementally.

## 2. Implemented Architecture — Milestone 1

~~~mermaid
flowchart TD
    CLI["Command-Line Arguments"] --> CHECK["check_endpoint()"]
    CHECK --> VALID["URL and Input Validation"]
    VALID --> CLIENT["HTTPX Client"]
    CLIENT --> SERVER["Controlled Localhost Server"]
    SERVER --> RESULT["CheckResult"]
    RESULT --> JSON["JSON Output"]
    JSON --> EXIT["Exit Code"]

    TEST["pytest"] -. "Verification" .-> CHECK
~~~

### How it works

1. The user provides a monitor ID and localhost URL.
2. The checker validates those inputs.
3. HTTPX sends an HTTP GET request.
4. The checker records the response or network error.
5. The result is classified as healthy or unhealthy.
6. The CLI prints JSON and returns an exit code.

A single failure is not treated as a confirmed incident.

## 3. Planned Serverless Architecture

> [!IMPORTANT]
> The diagram below is the target design, not an
> already deployed AWS environment.

~~~mermaid
flowchart TD
    SCH["EventBridge Scheduler"] --> CHECK["Check Lambda"]
    CHECK --> BUS["EventBridge Custom Bus"]
    BUS --> QUEUE["SQS Processing Queue"]
    QUEUE --> PROCESS["Processor Lambda"]
    PROCESS --> DB[("DynamoDB")]
    PROCESS --> SNS["SNS Notifications"]

    QUEUE -. "Failed messages" .-> DLQ["Processing DLQ"]

    DAILY["Daily Scheduler"] --> REPORT["Report Lambda"]
    DB --> REPORT
    REPORT --> S3[("Private S3 Reports")]

    CHECK -.-> CW["CloudWatch"]
    PROCESS -.-> CW
    REPORT -.-> CW
~~~

### Planned responsibilities

| Component | Responsibility |
|---|---|
| Scheduler | Trigger monitoring checks |
| Check Lambda | Perform endpoint health checks |
| EventBridge | Route health observation events |
| SQS | Buffer events for asynchronous processing |
| Processor Lambda | Apply incident rules |
| DynamoDB | Store monitoring and incident state |
| SNS | Send incident notifications |
| Report Lambda | Generate reliability reports |
| S3 | Store report files |
| CloudWatch | Record logs, metrics and alarms |

Event routing failures and processing failures will
require separate dead-letter-queue handling.

## 4. Implemented M02 Incident State Machine

~~~mermaid
stateDiagram-v2
    [*] --> UP
    UP --> SUSPECT: First failed check
    SUSPECT --> UP: Successful check
    SUSPECT --> DOWN: Third consecutive failure
    DOWN --> RECOVERING: First successful check
    RECOVERING --> UP: Second consecutive success
    RECOVERING --> DOWN: Another failed check
~~~

### Why use a state machine?

A temporary network issue should not necessarily
generate an outage notification.

Consecutive failure and recovery thresholds help
reduce alert noise and create more meaningful incidents.

## 5. Engineering Boundaries

The initial cloud implementation will use a small
allowlist of authorized HTTPS monitoring targets.

The production design must address duplicate events,
out-of-order processing, IAM permissions, failure
recovery, cost controls and infrastructure cleanup.

## 6. Architecture Evolution

| Milestone | Architecture contribution |
|---|---|
| M01 | Local HTTP monitoring engine |
| M02 | Incident state machine and event contracts |
| M03 | Initial AWS infrastructure |
| M04 | Asynchronous event processing |
| M05 | Notifications |
| M06 | Reliability and recovery mechanisms |
| M07 | Report generation |
| M08 | Deployment automation and security |
| M09 | Final validation and release |

## 7. M03 Infrastructure Foundation — Defined Locally

M03 defines one EventBridge custom bus, an SQS queue
and DLQ, and a DynamoDB state table in CloudFormation.

These resources have not been deployed.

The M01 checker and M02 incident engine are already
implemented locally. Cloud routing, durable processing
and notification services remain future work.

See [M03 Design](../milestones/M03/DESIGN.md).
