# M03 — IAM Security and Deployment Readiness Review

**Review date:** 2026-12-07

**Overall decision:** NOT READY FOR DEPLOYMENT

**Security outcome:** Selected IAM simulations passed.

**Deployment status:** NO DEPLOYMENT AUTHORIZED.

## 1. Scope

Stack: `uptimeledger-m03-dev`

Region: `ap-south-1`

Four CloudFormation resources:

- EventBridge custom event bus
- SQS processing queue
- SQS dead-letter queue
- DynamoDB on-demand table

## 2. Local Verification

- Local IAM policy copies match their reviewed drafts.
- Expected resource inventory matches the template.
- All four resources have DeletionPolicy: Delete.
- All four resources have UpdateReplacePolicy: Delete.
- DynamoDB billing mode is PAY_PER_REQUEST.
- DynamoDB PITR and deletion protection are disabled.
- No AWS write operation was performed by this review.

Local policy copies are not a live IAM policy export.

## 3. IAM Simulation Results

| Action or condition | Result | Evidence basis |
|---|---|---|
| IAM CreateRole | Denied | Screenshot verified |
| IAM AttachRolePolicy | Denied | Screenshot verified |
| CloudFormation CreateStack | Denied | Screenshot verified |
| CloudFormation UpdateStack | Denied | Screenshot verified |
| ValidateTemplate, ap-south-1 | Allowed | Screenshot verified |
| ValidateTemplate, us-east-1 | Denied | Screenshot verified |
| CreateChangeSet, approved context | Allowed | Screenshot verified |
| PassRole to CloudFormation | Allowed | User-reported |
| PassRole to EC2 | Denied | User-confirmed capture |
| DeleteStack, approved context | Allowed | User-confirmed capture |
| DynamoDB DescribeTable | Allowed | Screenshot verified |
| DynamoDB PutItem | Denied | Screenshot verified |
| SQS GetQueueAttributes | Allowed | Screenshot verified |
| SQS SendMessage | Denied | Screenshot verified |
| EventBridge DescribeEventBus | Allowed | Screenshot verified |
| EventBridge PutEvents | Denied | Screenshot verified |

Results apply to the simulated requests and supplied context.

## 4. Private Screenshot Evidence

Raw screenshots remain outside Git.

| Screenshot | Verification |
|---|---|
| `deployer-role-trust-created.png` | Present — SHA256 `fcf22981a60c9f3d190ec118a65e6b054f363eee7fdb5455c6c856ac3ffcaddd` |
| `deployer-caller-attached-raw.png` | Present — SHA256 `31d74df0c92dee8b8c812378d9148ec17a1b173d4017b6af1a2fa2189e3c3ac0` |
| `execution-role-trust-created-raw.png` | Present — SHA256 `3894c571e1ec1c0b0e7627361b0c334b88c5e8e0f8080bec447361284e6416f1` |
| `operator-role-switch-success-raw.png` | Present — SHA256 `b76dbe2622529361daa4dcae3ca9730ca6fb9b2b3b8324a952ddd5045213faa8` |
| `passrole-allowed-raw.png` | Present — SHA256 `572ad3e23fd7630cdc3774b560007c53e58eac3caff67aa14de44eec4c5c8bac` |
| `passrole-ec2-denied-raw.png` | Present — SHA256 `6155eeb0e6da4b091b1e0bc4bcfbd8f4dfbb88a16396040ddc095d68e8c9b453` |
| `deletestack-simulation-raw.png` | Present — SHA256 `0b2576afd294ce3c7c0183e385416f4cebb2a8ee0e072e995234e0b1d248861f` |
| `execution-role-dynamodb-simulation-raw.png` | Present — SHA256 `195e350f528cec9d87bc9d5a96bedb0b959387748beaa6ea22c41f73b9a494f9` |
| `execution-role-sqs-simulation-raw.png` | Present — SHA256 `323c5a5aece7190eaf32a961465f965a2e4c114b5100bb651b7d05c7328652b8` |
| `execution-role-eventbridge-simulation-raw.png` | Present — SHA256 `2a82065f5baf247d22920e0e7d210c837b9b5f0d84fbe657945f7e141c42c4e5` |

Missing private copies:

None

Do not commit raw screenshots containing account identifiers.

## 5. Remaining Authorization Risks

- Independently review the real AWS role policies and trust.
- Verify change-set describe, execute and delete permissions.
- Verify applicable stack and change-set ARN restrictions.
- Verify rollback and failed-deletion recovery procedures.
- Review exact execution-role lifecycle permissions.
- Confirm actual cost exposure and AWS budget safeguards.
- Confirm no conflicting stack or named resources exist.
- Verify final tests and CloudFormation lint.
- Review screenshot redactions before Git staging.
- Obtain explicit, recorded deployment authorization.

Simulation results do not guarantee real AWS success.

## 6. Deployment Decision

**NO-GO.**

Do not create or execute a real change set yet.

The deployment gate in DEPLOYMENT_GATE.md
must remain unchanged.

A later GO decision requires a separate approval
for the exact template revision, account, region,
roles, cost controls and teardown plan.

## 7. Outstanding Infrastructure Acceptance

- Authorized change-set creation and inspection
- Explicit execution approval
- Deployment and resource verification
- Failure and rollback evidence
- Authorized stack teardown
- Residual resource and billing verification
- M03 SQA acceptance

**NO DEPLOYMENT AUTHORIZED.**

## 8. Emergency Recovery Readiness Update

Review update: 2026-12-08 UTC.

The dedicated emergency recovery role is provisioned
and its restricted security controls have been verified.

- Live permission policy comparison: PASS.
- Authorization verification: 41/41 expected decisions.
- Temporary recovery activation: PASS.
- Read-only recovery inspection: PASS.
- Existing session denial before expiration: PASS.
- New session denial following relocking: PASS.

The recovery role was returned to its locked state.

Actual rollback, cancellation and failed-deletion
recovery remain unexecuted.

See [recovery security verification](RECOVERY_SECURITY_VERIFICATION.md).

The emergency recovery access-control blocker is resolved.

Final financial review, deployment gate consolidation,
explicit authorization and infrastructure lifecycle
verification remain outstanding.

**Overall deployment decision: NO-GO.**

**NO DEPLOYMENT AUTHORIZED.**
