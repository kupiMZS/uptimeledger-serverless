# M03 — Infrastructure Architecture and Design

> **Status:** Implemented, deployed, verified and safely removed

## 1. Architecture Goal

Create a small disposable CloudFormation foundation
that future UptimeLedger milestones can extend.

The M03 infrastructure should be understandable,
reproducible, inspectable and removable.

## 2. Planned Resources

| Logical resource | CloudFormation resource type |
|---|---|
| MonitoringEventBus | AWS::Events::EventBus |
| ProcessingQueue | AWS::SQS::Queue |
| ProcessingDeadLetterQueue | AWS::SQS::Queue |
| MonitorStateTable | AWS::DynamoDB::Table |

These logical names are proposed implementation targets.

The planned template location is:

    infrastructure/cloudformation/m03-core.yaml

The planned stack name is:

    uptimeledger-m03-dev

The deployment account and Region have not been selected.

## 3. Architecture Diagram

~~~mermaid
flowchart TD
    CF["M03 CloudFormation Template"]
    CF --> EB["EventBridge Custom Bus"]
    CF --> MAIN["SQS Standard Processing Queue"]
    CF --> DLQ["SQS Standard Dead-letter Queue"]
    CF --> TABLE[("DynamoDB Monitor State")]
    MAIN -->|"SQS redrive policy"| DLQ
    EB -. "M04: routing rule and queue policy" .-> MAIN
    MAIN -. "M04: processing Lambda" .-> TABLE
~~~

## 4. EventBridge Bus

The bus provides a future entry point for structured
monitoring observations.

M03 will not create an EventBridge rule or publish
scheduled events to the bus.

A future M04 integration must supply a matching rule,
appropriate permissions, and a tested event contract.

## 5. SQS Queue and Dead-letter Queue

Use standard queues unless a later design explicitly
requires FIFO behavior.

The source queue should reference the DLQ using
an SQS RedrivePolicy.

The implementation must use appropriate message
retention and receive settings that are reviewed
before deployment.

The DLQ is for failed SQS message processing.

It is different from an EventBridge rule-target DLQ,
which addresses failures delivering events to targets.

## 6. DynamoDB State Table

The proposed partition key is:

    monitor_id (String)

The table is intended to store one logical
state record for each monitored service.

Use on-demand capacity with PAY_PER_REQUEST.

The exact serialized incident state schema,
atomic update logic and concurrency handling
will be designed when M04 consumes this table.

M03 will not write production incident records.

## 7. Encryption and Permissions

The SQS queues should use SQS-managed encryption.

DynamoDB encryption at rest must be reviewed.

No public-access queue policy or broad cross-account
bus permission is permitted in this milestone.

Do not create Lambda execution roles before
their permissions are defined in later milestones.

## 8. CloudFormation Design

Use a single disposable development stack.

The template should include:

- Environment parameters
- Consistent resource tags where supported
- Safe resource naming
- Explicit resource dependencies where needed
- Useful nonsensitive outputs
- Clearly documented cleanup behavior

Avoid Retain policies for intentionally disposable
sandbox data unless an exception is approved.

## 9. Dependency Model

~~~mermaid
flowchart TD
    A["CloudFormation Stack"] --> B["Event Bus"]
    A --> C["Dead-letter Queue"]
    C --> D["Processing Queue with RedrivePolicy"]
    A --> E["Monitor State Table"]
    D -. "Future M04 rule target" .-> B
~~~

CloudFormation manages deployment dependencies.

This diagram does not imply that messages are
already flowing between components.

## 10. Out of Scope

- Lambda functions and their execution roles
- EventBridge rules or Scheduler schedules
- Production HTTP monitoring
- SNS alerting
- Incident history and reporting
- S3 report storage
- Multi-region deployments
- CI/CD automation
- Production access permissions

## 11. Future Integration Risks

M02 currently expects contiguous per-monitor
event sequence numbers.

Standard asynchronous delivery does not by itself
establish that M04 will process these in order.

M04 must explicitly address event ordering,
idempotency, concurrent updates and replay.

## 12. Verification Boundary

No CloudFormation deployment has occurred.

Design acceptance will require offline validation
and, where approved, actual resource and cleanup evidence.

## 13. Official References

- [CloudFormation Event Bus](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-events-eventbus.html)
- [CloudFormation SQS Queue](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-sqs-queue.html)
- [CloudFormation DynamoDB Table](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-dynamodb-table.html)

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
