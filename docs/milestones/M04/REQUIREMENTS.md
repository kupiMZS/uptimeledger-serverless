# M04 — Requirements

## 1. Scope

M04 implements asynchronous consumption and persistence of health-observation events. It begins at an EventBridge custom bus and ends with durable monitor-state persistence in DynamoDB.

The component that creates observations and publishes them to EventBridge is outside this milestone's template.

## 2. Functional requirements

| ID | Requirement | Verification approach |
|---|---|---|
| FR-01 | Accept events with source `uptimeledger.monitoring`. | Event parser unit tests |
| FR-02 | Accept the `HealthObservation` detail type. | Event parser unit tests |
| FR-03 | Reject malformed JSON, invalid envelopes, and invalid observation data. | Negative parser tests |
| FR-04 | Apply the existing M02 incident transition rules. | Processor transition tests |
| FR-05 | Keep state isolated by `monitor_id`. | Processor unit tests |
| FR-06 | Persist the resulting state in DynamoDB. | Store tests and later live verification |
| FR-07 | Use conditional writes to prevent stale/concurrent state replacement. | Conditional-write and conflict tests |
| FR-08 | Avoid rewriting state for duplicate or stale observations. | Processor tests |
| FR-09 | Process SQS batches and report failed message IDs individually. | Partial-batch tests |
| FR-10 | Route matching EventBridge events to the processing queue. | CloudFormation structural tests |
| FR-11 | Use separate DLQs for EventBridge delivery and SQS processing failures. | CloudFormation structural tests |
| FR-12 | Build a deployable Lambda ZIP from locked dependencies. | Build-script and archive checks |

## 3. Nonfunctional requirements

- **Security:** Lambda permissions are scoped to the processing queue, monitor-state table, and processor log group.
- **Transport security:** SQS queues use SQS-managed server-side encryption (SSE-SQS).
- **Storage security:** DynamoDB encrypts table data at rest by default using an AWS-owned key.
- **Concurrency:** Lambda reserved concurrency and event-source maximum concurrency are bounded.
- **Reliability:** SQS visibility timeout is six times the Lambda timeout; processing redrive is configured.
- **Observability:** Lambda writes to a dedicated CloudWatch log group with seven-day retention.
- **Reproducibility:** Dependencies are locked and exported with hashes for packaging.
- **Cost control:** DynamoDB uses on-demand billing; the template does not create recurring schedules.
- **Lifecycle:** Resources are disposable and configured for stack deletion. This is not a production data-retention design.

## 4. Constraints and assumptions

1. The event producer must publish to the custom bus using separately authorized permissions.
2. The Lambda artifact must exist in an approved S3 bucket in the deployment Region.
3. `LambdaCodeBucket` and `LambdaCodeKey` are required CloudFormation parameters; the template does not create the artifact bucket.
4. The event detail schema is defined by the application's `Observation` model and validation logic.
5. Live AWS verification is not implied by successful local tests.
6. Deployment, test duration, and spending limits require a separate explicit approval.

## 5. Out of scope

- Scheduled endpoint checks.
- A producer/check Lambda.
- Incident notification delivery.
- Reporting and S3 report archives.
- Production backup and disaster recovery.
- Cross-Region processing.
