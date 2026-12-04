# M03 — Dedicated Deployment Identity Design

> Status: PROPOSED — security approval pending.
>
> **NO DEPLOYMENT AUTHORIZED.**

## 1. Objective

Deploy and maintain the M03 CloudFormation stack
without relying on the existing broadly privileged
IAM user.

The target stack is uptimeledger-m03-dev in
ap-south-1.

## 2. Proposed Identity Architecture

Human operator
  -> Approved temporary-credential source
  -> Dedicated M03 deployment role
  -> Reviewed CloudFormation change sets
  -> M03 CloudFormation execution role
  -> Four approved infrastructure resources

No IAM resources are part of the M03 stack template.

## 3. Deployment Identity

Preferred access method:
IAM Identity Center organization instance,
if available and independently approved.

Alternative under review:
A dedicated deployment role assumed through
AWS STS using an appropriately authorized
human identity and temporary credentials.

The alternative requires trust-policy review,
authorization checks and MFA consideration.

Neither access method has been authorized.

Requirements:

- Temporary credentials
- Dedicated M03 permission set or equivalent role
- No unrelated AWS managed full-access policies
- M03 caller policy reviewed before use
- No direct CreateStack or UpdateStack grant
- No IAM administration grant
- No broader permissions from unrelated policies
- Account and organization controls reviewed

The existing IAM user must not be used as proof
of least-privilege enforcement.

The IAM Identity Center console in ap-south-1
displayed the Enable onboarding screen.

No configured instance was visible in that
account and Region context.

Other Regions and organization-level setup
have not been independently verified.

Do not enable IAM Identity Center merely to
proceed with M03.

No identity is created by this design document.

## 4. CloudFormation Execution Role

Proposed role name:
uptimeledger-m03-cfn-execution

Trust principal:
cloudformation.amazonaws.com

Permissions:
infrastructure/iam/m03/execution.DRAFT.json

Allowed resources:

- M03 EventBridge custom event bus
- M03 SQS processing queue
- M03 SQS dead-letter queue
- M03 DynamoDB monitor-state table

Exact resource ARNs remain required.

Changing resource names requires separate
authorization and IAM review.

The execution role's trust policy, service
assumption and effective permissions must be
validated before use.

## 5. CloudFormation Workflow

Allowed workflow:

1. Review template changes locally
2. Run lint and automated tests
3. Review a proposed change set
4. Obtain explicit deployment authorization
5. Execute only the authorized change set
6. Inspect stack and resource status
7. Validate rollback and teardown readiness

The caller policy must restrict the execution
role, stack, Region, change-set operations
and supported resource types.

The current IAM policy compatibility has not
been established against live AWS authorization.

## 6. Cost Controls

The M03 template must retain:

- Four approved resources only
- DynamoDB PAY_PER_REQUEST billing
- DynamoDB PITR disabled
- DynamoDB deletion protection disabled
- No event schedules or active workloads
- No unapproved recurring resource costs

Cost-sensitive in-place updates require review.

## 7. Important Security Limitation

CloudFormation can continue using an associated
service role for later stack operations.

Therefore, authorization must be reviewed
for every identity able to operate the stack.

Narrow permissions on one identity do not
restrict other independently privileged identities.

## 8. Pending Approval Checklist

- Identity Center organization-instance availability
  or alternate STS role path reviewed
- Dedicated deployment principal selected
- Caller policy independently reviewed
- Execution-role permissions independently reviewed
- Service-role trust compatibility verified
- Effective permissions evaluated
- Existing broad-permission exposure addressed
- Resource replacement controls established
- Cost and teardown review completed
- Explicit deployment authorization documented

## 9. Decision

Design recorded for review only.

No IAM identity, IAM policy, role, AWS stack
or infrastructure resource has been created.

**NO DEPLOYMENT AUTHORIZED.**

## 10. Console Availability Evidence

Observed on 4 December 2026:

- AWS Region: ap-south-1
- IAM Identity Center Enable screen displayed
- No configured instance visible in that context
- No Identity Center activation performed
- No permission sets or assignments created
- No IAM roles created

An IAM Identity Center account instance is
not a substitute for organization-instance
AWS account access.

A separately authorized STS AssumeRole
workflow remains a possible alternative.

The existing broadly privileged IAM user
is not approved for M03 deployment.

Both approaches require further security
review before implementation.

**NO DEPLOYMENT AUTHORIZED.**
