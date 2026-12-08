# M03 — IAM Policy Review

> Status: Partially verified — deployment not approved
>
> Dedicated IAM identities and roles have been configured. Selected live authorization checks have passed.

## 1. Draft Artifacts

- infrastructure/iam/m03/trust.DRAFT.json
- infrastructure/iam/m03/execution.DRAFT.json
- infrastructure/iam/m03/caller.DRAFT.json

All account IDs remain placeholders.

## 2. Security Design

The deployment initiator and CloudFormation execution
role have separate responsibility boundaries.

The execution role is restricted to the four named
EventBridge, SQS and DynamoDB resources.

The caller policy restricts the intended stack,
execution role, Region and declared resource types.

## 3. Outstanding Verification

- Verify each IAM action and resource ARN
- Verify CloudFormation resource-type condition behavior
- Verify required CloudFormation tagging permissions
- Verify execution-role trust-policy hardening
- Determine whether additional DynamoDB operations
  are required for the declared table settings
- Confirm policy compatibility with stack deletion
- Check permission boundaries and existing explicit denies
- Obtain independent policy review before any AWS use

The draft does not authorize IAM creation.

## 4. Existing Broad Permissions

The existing IAM user has broader managed permissions.

Attaching a narrow Allow policy to that same identity
would NOT remove its existing broad permissions.

A dedicated deployment identity, revised managed
policies, or other effective permission boundary
requires separate security review and authorization.

## 5. Safety

- Do not use these drafts directly in AWS
- Do not create or attach policies automatically
- Do not create a service role without authorization
- Do not deploy or delete CloudFormation resources
- Do not weaken restrictions to bypass AccessDenied

Static JSON validation alone cannot establish
effective AWS permissions.

## 6. Decision

**NO DEPLOYMENT AUTHORIZED.**

## 7. AWS Authorization Reference Findings

Status: OPEN — further review required.

### Finding IAM-01: CloudFormation resource types

The caller policy requires the cloudformation:ResourceTypes
condition key. The future CreateChangeSet request must
supply the matching ResourceTypes parameter explicitly.

The CloudFormation template must be independently checked
against the approved resource-type inventory.

### Finding IAM-02: Change-set tagging

The caller draft grants CloudFormation tagging permissions
on the stack ARN. Change-set ARN coverage and actual
tagging requirements must be reviewed before deployment.

### Finding IAM-03: Existing broad permissions

The current IAM user's existing managed policies may grant
additional access. Attaching this narrow Allow policy
does not remove those permissions.

An independently restricted identity or appropriately
approved permission controls are required.

### Finding IAM-04: Service-role trust

The service principal is syntactically correct, but
trust-policy hardening and supported source conditions
have not been independently verified.

### Finding IAM-05: Deployment lifecycle

Review exact CloudFormation, EventBridge, SQS and DynamoDB
permissions for creation, tagging, inspection, rollback
and deletion. Check DynamoDB recovery-setting operations.

At this historical review checkpoint, live IAM testing had not occurred. See Section 12 for current results.

## 8. Review Decision

The three JSON policies are DRAFT ONLY.
They are not certified as complete or least-privilege
AWS deployment policies.

**NO DEPLOYMENT AUTHORIZED.**

## 9. IAM-02 Draft Refinement

The caller draft now separates CloudFormation tagging
from general stack operations.

TagResource and UntagResource are restricted to:

- The intended M03 stack ARN
- Change-set ARNs named uptimeledger-m03-*

All operations remain restricted to ap-south-1.

IAM-02 is partially addressed at the policy-design
level. API authorization and lifecycle behavior remain
unverified.

Future change-set names must follow the documented
uptimeledger-m03-* naming convention.

The draft is not approved for AWS use.

**NO DEPLOYMENT AUTHORIZED.**

## 10. Change-Set Execution Boundary

The caller policy now restricts change-set names
to the uptimeledger-m03-* naming convention.

The restriction applies to:

- CreateChangeSet
- DescribeChangeSet
- ExecuteChangeSet
- DeleteChangeSet

Stack inspection and deletion permissions remain
in the separate stack-operation statement.

The CloudFormation ResourceTypes restriction
remains required for change-set creation.

This is a draft policy-level restriction.
Actual AWS authorization has not been tested.

Existing broader IAM permissions may bypass
restrictions expressed only as Allow statements.

Role trust, effective permissions, and deployment
behavior require further independent review.

**NO DEPLOYMENT AUTHORIZED.**


## 10A. Stack Deletion Role Binding and Trust Review

### 10A.1 DeleteStack restriction

The cloudformation:DeleteStack permission is separated
from general stack inspection and change-set operations.

It is restricted to:

- The uptimeledger-m03-dev stack ARN
- The ap-south-1 Region
- The exact uptimeledger-m03-cfn-execution role ARN

The cloudformation:RoleArn condition must be satisfied
when performing the stack deletion request.

### 10A.2 Execution-role reuse

CloudFormation can continue using a service role
associated with a stack for subsequent operations.

Other principals with permissions to operate on that
stack can use its associated service role even without
iam:PassRole.

Therefore, the execution role must remain least-privileged
and access to the M03 stack must remain restricted.

### 10A.3 Trust-policy decision

The standard CloudFormation service principal remains:

cloudformation.amazonaws.com

No aws:SourceArn or aws:SourceAccount condition is
added without service-specific evidence that the
ordinary CloudFormation stack role integration
supports those conditions.

The trust policy remains subject to final review.

This refinement is a draft-policy improvement only.

**NO DEPLOYMENT AUTHORIZED.**

## 11. In-Place Update Lifecycle — Option A

Status: DRAFT — pending final AWS authorization review.

### 11.1 Approved lifecycle

M03 supports CloudFormation-managed in-place updates
for the four approved infrastructure resources.

Resource replacements require a separate IAM review
and authorization before changing exact resource ARNs.

### 11.2 Additional execution permissions

- events:UntagResource
- sqs:UntagQueue
- dynamodb:UpdateTable
- dynamodb:UntagResource

Tag-removal actions are separately scoped to the
approved resource ARNs and to the Environment and
Milestone tag keys.

The Project tag cannot be removed through these
new tag-removal statements.

Existing tag-writing permissions are unchanged;
these statements do not establish tag immutability.

### 11.3 DynamoDB PITR decision

PointInTimeRecoveryEnabled remains false in the
reviewed M03 CloudFormation template.

dynamodb:UpdateContinuousBackups is NOT granted.

dynamodb:DescribeContinuousBackups remains available
for inspection.

This is a draft execution-role restriction, not a
guarantee about other IAM principals or policies.

CloudFormation lifecycle compatibility must still
be verified before any real deployment.

### 11.4 Update restrictions

Only the exact M03 resource ARNs are permitted.

A resource replacement with a different physical
name requires explicit IAM policy review.

dynamodb:UpdateTable and sqs:SetQueueAttributes
can change configurations that affect cost or
security; every change set requires review.

Do not add direct cloudformation:UpdateStack
permission to the caller policy.

No application data-plane or IAM administration
permissions are granted.

### 11.5 Remaining risks

- Existing broader AWS permissions require review
- Effective IAM permissions are not yet verified
- The initial and update lifecycles are not tested
- IAM conditions are not a substitute for reviewed
  CloudFormation templates and change sets
- Current permissions are not authorized for AWS use

**NO DEPLOYMENT AUTHORIZED.**

## 12. Live Caller Policy Verification

Verification date: 2026-12-07.

Sections 1–11 retain historical design decisions
and draft-stage findings. This section records the
subsequent live caller-policy verification.

### 12.1 Identity

Live checks used the dedicated assumed role:

uptimeledger-m03-deployer

The reusable CLI profile uses the dedicated operator
as its source profile and requests a 900-second
role session.

The existing broad IAM user is not the M03
deployment identity.

### 12.2 Policy correction

The caller policy was extended from seven to
ten statements.

The following statement identifiers were added:

- InspectOnlyM03EventBus
- InspectOnlyM03Queues
- InspectOnlyM03Table

The original seven statements were preserved.

The saved live policy matched the prepared
account-specific revised policy.

Account-specific JSON files remain outside
the Git repository.

### 12.3 Verified outcomes

- Full regression: 96 passed
- Live API retest: 8 passed
- Additional negative authorization: 6 passed
- Live policy comparison: 10 statements matched
- Mumbai template validation: successful
- Virginia template validation: denied
- Unrelated default event bus inspection: denied
- Broad IAM and service enumeration: denied

### 12.4 Remaining limitations

The targeted resource-inspection defect is resolved.

This verification does not certify all effective
permissions or establish complete least privilege.

The following remain outstanding:

- Existing-queue attribute inspection
- Actual DynamoDB PITR configuration
- CloudFormation create/update/delete lifecycle
- Actual emergency rollback execution (access controls verified in Section 13)
- Final pricing and billing safeguards
- Explicit infrastructure deployment authorization

See [live verification evidence](evidence/iam-live-caller-verification.txt)
and [defect M03-IAM-002](DEFECT_LOG.md).

**NO DEPLOYMENT AUTHORIZED.**

## 13. Emergency Recovery Policy Verification

The dedicated uptimeledger-m03-recovery role was
provisioned separately from the normal deployer.

The recovery policy restricts stack inspection and
exceptional recovery actions to the M03 development
stack in ap-south-1.

Rollback operations require the approved execution role.
PassRole is restricted to that role and CloudFormation.

The live permission policy matched the validated
account-specific policy copy.

Authorization verification recorded 41/41 expected
decisions, including 39 simulator decisions and two
live STS checks.

The subsequent read-only recovery security drill passed,
including temporary activation, session identity,
stack inspection, relocking and session revocation.

Actual rollback and cancellation operations were
not executed.

See [recovery verification](evidence/RECOVERY_SECURITY_VERIFICATION.md).

**NO DEPLOYMENT AUTHORIZED.**

## Final Live Caller Policy Correction

The authorized DescribeChangeSet correction is
documented in the [defect log](DEFECT_LOG.md).

The final caller policy retains ten statements.
Only the DescribeChangeSet action was relocated.

Read-only change-set inspection, normal execution
and authorized stack deletion succeeded.

Complete effective permissions and actual failed-stack
recovery behavior remain uncertified.
