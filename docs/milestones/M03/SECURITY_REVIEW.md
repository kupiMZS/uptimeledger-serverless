# M03 — Security Review and Threat Model

> **Status:** Offline template checks passed; live review pending

## 1. Scope

Review the infrastructure template and potential
permissions before any AWS resources are created.

## 2. Threats and Planned Controls

| Risk | Planned control |
|---|---|
| Wrong AWS account | Verify identity before deployment |
| Wrong AWS Region | Explicitly select and verify Region |
| Public resource access | No public queue policies |
| Broad IAM permissions | No wildcard administrator grants |
| Secret exposure | No credentials in Git or outputs |
| Unencrypted messages | SQS-managed encryption |
| Excessive resource creation | Allowlist resource types |
| Message loss | SQS redrive policy and DLQ |
| Failed deletion | Resource inventory after teardown |
| Unapproved runtime traffic | No scheduler, rule or Lambda in M03 |

## 3. Identity and Access

M03 planning does not require AWS credentials.

Before any deployment, document the intended
principal and minimum required CloudFormation
and underlying service permissions.

Never paste AWS access keys into chat or Git.

## 4. SQS and EventBridge Permissions

M03 does not connect the event bus to SQS.

A future event-routing rule will require
the appropriate target permissions.

M04 must verify that policy separately.

## 5. Data and Encryption

Queue messages should use encryption at rest.

DynamoDB encryption controls must be reviewed.

The M03 test table must not contain confidential
production data.

## 6. Residual Risk

Local validation does not establish cloud security.

IAM evaluation, actual policy inspection,
resource inventory and runtime behavior
remain unverified until approved cloud tests.

## 7. Assessment

Security planning is documented.

Selected template-level security checks passed offline. Live AWS security verification remains pending.
