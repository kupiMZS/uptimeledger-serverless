# M04 — Teardown Plan

## 1. Purpose

Define safe removal of the disposable M04 stack after live testing, but do not perform teardown without explicit authorization.

## 2. Expected stack-managed resources

The template's stack-managed resources include:
- EventBridge custom bus and routing rule.
- Processing queue, processing DLQ, and routing DLQ.
- DynamoDB monitor-state table.
- Queue policy.
- Lambda processor function and event source mapping.
- Lambda processor execution role.
- CloudWatch log group.

## 3. Data-loss warning

The template uses `DeletionPolicy: Delete` and `UpdateReplacePolicy: Delete`. Teardown therefore removes stack-managed resources and their data.

Before teardown:
- Confirm the exact stack ID, account, and Region.
- Confirm the resource inventory belongs to the approved M04 stack.
- Confirm whether any queue messages or DynamoDB state must be retained.
- Export any evidence that must survive deletion.
- Obtain explicit teardown authorization for the exact stack and scope.

## 4. Execution boundary

This plan is not permission to delete resources. A future teardown procedure must use the approved deployment identity and CloudFormation execution role, and must not modify unrelated resources.

## 5. Read-only residual verification

After an authorized deletion, verify:
- CloudFormation stack is absent.
- EventBridge bus and rule are absent.
- Processing queue and both DLQs are absent.
- DynamoDB table is absent.
- Lambda function and event source mapping are absent.
- Stack-managed log group and processor role are absent.

Separately managed deployment roles, the artifact bucket, and unrelated resources must remain unchanged unless separately authorized.

## 6. Separately Managed Deployment Prerequisites

The dedicated artifact bucket and customer-managed
processor permissions boundary are external to the
M04 CloudFormation stack.

Stack deletion does not remove these separately
managed resources.

Artifact cleanup, bucket deletion and boundary-policy
deletion require their own reviewed authorization.

Verify that the processor role no longer exists before
considering removal of its permissions boundary.
