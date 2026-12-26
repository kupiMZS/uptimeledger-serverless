# M04 — Deployment Authorization Gate

> **Status: BLOCKED — local implementation and offline verification only. No M04 live deployment is authorized by this document.**

## 1. Purpose

This gate separates local development from operations that create or modify AWS resources.

## 2. Current boundary

Permitted without live deployment authorization:
- Local source changes.
- Local tests and static analysis.
- CloudFormation template linting.
- Local Lambda packaging and ZIP inspection.
- Documentation and evidence preparation.

Not authorized by this document:
- Uploading artifacts to AWS.
- Creating or updating an M04 CloudFormation stack.
- Creating Lambda, EventBridge, SQS, DynamoDB, or IAM resources.
- Publishing live events or generating application traffic.
- Running load tests.
- Deleting M04 resources.

## 3. Deployment prerequisites

Before seeking deployment authorization:
- Final regression suite passes.
- Ruff and lock checks pass.
- Both M03 and M04 templates pass linting.
- Lambda ZIP builds and passes isolated import and archive checks.
- Artifact SHA-256 is recorded.
- Artifact bucket, object key, stack name, Region, account, and deployment roles are identified.
- IAM policy is reviewed for the exact operations required.
- Cost estimate, budget, test duration, and cleanup plan are reviewed.
- The exact change set is inspected before any execution approval.

## 4. Required separation of approvals

Change-set creation/inspection, change-set execution, application traffic testing, and teardown are separate operational decisions. Approval for one does not authorize the others.

## 5. Deployment decision

**No user authorization for M04 live deployment is recorded here.**

Do not infer authorization from prior M03 approvals. M03 and M04 are different stacks and scopes.

## 6. Additional Security Prerequisites

Before deployment:

- Validate the 13 IAM policy drafts using AWS tools.
- Verify live deployment identities and permissions.
- Provision and verify the approved processor boundary.
- Confirm artifact bucket ownership and security settings.
- Verify positive and negative authorization decisions.
- Establish an authorized exceptional recovery procedure.
- Reconfirm financial readiness.

Static IAM and regression checks have passed.

**NO M04 LIVE DEPLOYMENT AUTHORIZED.**
