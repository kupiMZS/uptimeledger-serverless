# M03 — IAM Role Trust Boundary Review

> Status: DRAFT — security approval pending.
>
> **NO DEPLOYMENT AUTHORIZED.**

## 1. Purpose

Define the trust boundaries for a dedicated
UptimeLedger M03 deployment role and the
separate CloudFormation execution role.

No IAM resources are created by this review.

## 2. Deployment Role

Proposed name:
uptimeledger-m03-deployer

Purpose:
Manage reviewed M03 CloudFormation operations.

Proposed permissions:
infrastructure/iam/m03/caller.DRAFT.json

Trust requirements:

- An explicitly approved human principal
- Exact principal ARN, determined by an
  authorized AWS administrator
- Temporary STS credentials
- MFA requirements reviewed and enforced
  where applicable
- No broad account-root trust by default
- No wildcard trust principals
- No unrelated full-access policies

The principal has not yet been selected.

No deployer trust-policy JSON will be generated
until the approved principal is known.

The existing broadly privileged IAM user is
not an approved M03 deployment principal.

## 3. CloudFormation Execution Role

Proposed name:
uptimeledger-m03-cfn-execution

Trust principal:
cloudformation.amazonaws.com

Proposed trust policy:
infrastructure/iam/m03/trust.DRAFT.json

Proposed permissions:
infrastructure/iam/m03/execution.DRAFT.json

The role manages only the four exact M03
resource ARNs in ap-south-1.

No application data-plane permissions.

No DynamoDB PITR modification permission.

## 4. Trust Hardening Review

The existing service trust policy has a
CloudFormation service principal.

Potential aws:SourceArn and aws:SourceAccount
restrictions require compatibility verification
for ordinary CloudFormation stack service roles.

Documentation for CloudFormation extensions
must not be assumed to apply identically
to ordinary stack execution roles.

Do not add unverified conditions that might
break service-role assumption or stack teardown.

## 5. Permission Separation

Human deployer:
- CloudFormation change-set operations
- Restricted stack inspection and deletion
- PassRole only for the M03 execution role

CloudFormation execution role:
- EventBridge infrastructure operations
- SQS infrastructure operations
- DynamoDB infrastructure operations
- Exact resource ARN restrictions

Neither proposed role is authorized
to administer IAM roles.

The original IAM user's broader permissions
remain a separate security concern.

## 6. Outstanding Decisions

- Approved human deployment principal
- Exact trust-policy principal ARN
- MFA requirements and session duration
- Role-provisioning administrator
- Effective permissions and policy simulation
- CloudFormation service-role trust hardening
- Change-set create/update compatibility
- Rollback and teardown permissions
- Separate cost and deployment authorization

## 7. Current Decision

The role architecture has passed preliminary
static review only.

No roles have been provisioned.
No permissions have been attached.
No CloudFormation resources have been created.

**NO DEPLOYMENT AUTHORIZED.**
