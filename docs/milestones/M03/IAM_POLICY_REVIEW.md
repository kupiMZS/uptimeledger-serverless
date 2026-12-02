# M03 — IAM Policy Review

> Status: DRAFT — not approved
>
> No IAM resources have been created.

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

No live IAM test or policy authorization has occurred.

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
