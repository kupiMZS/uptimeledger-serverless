# M04 — Cost Review

## 1. Cost model

M04 uses usage-based services:

- EventBridge custom event bus and rule.
- SQS processing queue and two DLQs.
- Lambda invocations and execution duration.
- DynamoDB on-demand reads and writes.
- CloudWatch log ingestion and storage.
- S3 storage for the separately managed Lambda artifact.

## 2. Cost-control settings

| Area | Configuration | Cost/reliability implication |
|---|---|---|
| DynamoDB | `PAY_PER_REQUEST` | No provisioned read/write capacity |
| Encryption | SQS SSE-SQS and DynamoDB AWS-owned key defaults | No additional encryption or customer-managed KMS key charges |
| Lambda | 256 MB, 30-second timeout | Bounded function configuration |
| Lambda concurrency | Reserved concurrency 2 | Limits simultaneous execution |
| Event source mapping | Maximum concurrency 2 | Limits queue-driven parallelism |
| SQS processing queue | 4-day retention | Bounds message retention |
| DLQs | 14-day retention | Retains failed messages for investigation |
| CloudWatch logs | 7-day retention | Limits log storage duration |
| Scheduler | Not included | No recurring invocation cost from this template |

## 3. Cost limitations

An exact cost estimate cannot be derived from the template alone. It depends on event volume, message size, Lambda duration, DynamoDB request volume, log volume, and Region pricing.

No M04 spending allowance is assumed by this document. Obtain a separate approved budget before live deployment or load testing.

## 4. Operational recommendations

- Use a small, controlled event sample during initial verification.
- Avoid generating load until concurrency and cost limits are reviewed.
- Monitor queue depth, oldest-message age, Lambda duration, errors, and DynamoDB consumed capacity.
- Delete disposable stack resources only after explicit teardown authorization.
- Remember that stack deletion destroys queued messages and DynamoDB state.
