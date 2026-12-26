# M04 — Live Verification Evidence

**Status: Not performed.**

No M04 live AWS deployment or integration test is claimed.

Complete this record only after separate authorization and actual execution.

## Deployment record

| Field | Actual value |
|---|---|
| AWS account | Pending |
| Region | Pending |
| Stack name and stack ID | Pending |
| Deployment revision | Pending |
| CloudFormation change-set ID | Pending |
| Lambda artifact S3 key | Pending |
| Lambda artifact SHA-256 | Pending |
| Deployment timestamp | Pending |
| Teardown timestamp | Pending |

## Live verification checklist

- [ ] Change set reviewed and exact resources approved.
- [ ] Stack creation completed.
- [ ] Expected resource inventory verified.
- [ ] EventBridge bus and routing rule verified.
- [ ] Processing queue and both DLQs verified.
- [ ] Lambda function configuration and execution role verified.
- [ ] Event source mapping enabled and partial batch response configured.
- [ ] Controlled observation event published by an authorized producer.
- [ ] Message consumed by Lambda.
- [ ] Expected DynamoDB state verified.
- [ ] Failure path and DLQ behavior tested only if separately authorized.
- [ ] Teardown separately authorized and completed.
- [ ] Residual-resource verification completed.

## Evidence policy

Attach genuine screenshots or command output. Redact account identifiers, credentials, tokens, and other sensitive values. Never create screenshots that imply a live test occurred when it did not.
