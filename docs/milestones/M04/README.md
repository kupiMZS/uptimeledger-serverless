# M04 — Event-Driven Processing Pipeline

**Status:** Local implementation and offline verification passed. Live AWS deployment and integration verification remain pending.

## 1. Purpose

M04 adds the asynchronous processing layer to UptimeLedger. It receives health-observation events through an EventBridge custom bus, routes matching events to an SQS queue, processes messages with an AWS Lambda function, applies the M02 incident state machine, and persists monitor state in DynamoDB.

M04 is a consumer and persistence pipeline. It does not create monitoring schedules, run endpoint checks, or send incident notifications.

## 2. Objectives

- Accept the documented `uptimeledger.monitoring` / `HealthObservation` event envelope.
- Validate event content before applying incident transitions.
- Reuse the M02 incident state machine.
- Persist state per monitor in DynamoDB.
- Prevent stale or concurrent updates from overwriting newer state.
- Process SQS batches while reporting individual message failures.
- Separate EventBridge delivery failures from Lambda/SQS processing failures.
- Package the Lambda with locked, hash-verified dependencies.
- Define the AWS resources and permissions through CloudFormation.

## 3. Architecture

```mermaid
flowchart TD
    BUS["EventBridge custom bus"] --> RULE["Observation routing rule"]
    RULE --> QUEUE["SQS processing queue"]
    QUEUE --> MAP["Lambda event source mapping"]
    MAP --> LAMBDA["Processor Lambda"]
    LAMBDA --> PROC["M04 processor"]
    PROC --> STATE["DynamoDB monitor-state table"]

    RULE -. "Delivery failures" .-> ROUTEDLQ["Routing DLQ"]
    QUEUE -. "Repeated processing failures" .-> DLQ["Processing DLQ"]
    LAMBDA --> LOGS["CloudWatch log group"]
```

The event producer is outside this milestone's CloudFormation template. A producer must publish events to the custom bus using separately authorized permissions.

## 4. AWS resources

The M04 template defines 11 resources:

1. EventBridge custom event bus.
2. SQS processing queue.
3. SQS processing dead-letter queue.
4. DynamoDB monitor-state table.
5. SQS routing dead-letter queue.
6. EventBridge observation routing rule.
7. SQS queue policy for EventBridge delivery.
8. CloudWatch log group.
9. Lambda processor execution role.
10. Lambda processor function.
11. Lambda SQS event source mapping.

The template uses stack-derived names. The stack name and artifact bucket/key must be selected and reviewed at the deployment gate.

## 5. Processing behavior

1. EventBridge matches the event source and detail type.
2. The matching event is delivered to the processing queue.
3. Lambda polls the queue through its event source mapping.
4. The handler obtains a cached DynamoDB state-store instance.
5. The processor parses and validates each observation.
6. The M02 transition function determines the next incident state.
7. DynamoDB conditional writes protect the state sequence.
8. Failed records are returned through the SQS partial-batch response contract.

## 6. Failure handling

- EventBridge target delivery has a separate routing DLQ.
- SQS processing uses a separate processing DLQ.
- The processing queue redrives a message after five receives.
- Lambda reports failed message identifiers individually.
- Duplicate, stale, conflicting, and out-of-order observations are handled by the processor and incident-state rules.

## 7. Explicit exclusions

M04 does not include:

- EventBridge Scheduler or recurring monitoring.
- A check Lambda or event-producing service.
- SNS or other incident notifications.
- Daily reporting or S3 report storage.
- Production backup, point-in-time recovery, or deletion protection.
- Live AWS deployment evidence until a separately reviewed deployment is authorized.

These boundaries prevent the M04 consumer pipeline from being represented as a complete production monitoring service.

## 8. Runtime and packaging

The CloudFormation template specifies the `python3.15` Lambda runtime on `x86_64`. AWS announced Python 3.15 general availability for Lambda Event Functions on 20 November 2026. See the [AWS announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-python-315/) and [Python Lambda documentation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html).

The build script exports locked production dependencies, installs hash-verified binary wheels for the target Linux platform, copies the application package, performs an isolated import check, and creates a ZIP archive.

## 9. Verification status

The earlier development checkpoint recorded 40 focused
tests and 136 full regression tests passing.

Final offline verification on 2026-12-12 recorded:

- 150 regression tests passed.
- Ruff lint and formatting passed.
- Dependency lock verification passed.
- Both CloudFormation templates passed linting.
- Lambda packaging, isolated imports and ZIP integrity passed.

Offline revalidation on 2026-12-26 reproduced these
successful checks and the exact historical Lambda
artifact SHA-256 checksum.

See the [test report](TEST_REPORT.md) and
[offline revalidation record](evidence/OFFLINE_REVALIDATION_2026-12-26.md).

No live M04 AWS deployment or integration test
has been performed.

## 10. Completion criteria

M04 can be considered offline-complete when:

- The full regression suite passes after all M04 files are included.
- Ruff lint and formatting checks pass.
- The dependency lock is consistent.
- Both M03 and M04 CloudFormation templates pass linting.
- Static infrastructure tests pass.
- The Lambda artifact builds, imports in isolation, and passes ZIP integrity checks.
- Documentation and evidence are reviewed.
- No unapproved files are included in the commit.

Live deployment acceptance is a separate gate requiring explicit authorization.

## 11. Deployment Security Refinement

The CloudFormation template now references a separate
processor permissions boundary.

All 13 IAM policy drafts and the artifact storage
design have been prepared locally.

The additional nine IAM security tests passed,
bringing the full regression result to 159/159.

See:
- [IAM deployment plan](IAM_DEPLOYMENT_PLAN.DRAFT.md)
- [Artifact storage plan](ARTIFACT_STORAGE_PLAN.DRAFT.md)
- [IAM static verification](evidence/IAM_STATIC_VERIFICATION.md)

Live authorization and deployment remain pending.
