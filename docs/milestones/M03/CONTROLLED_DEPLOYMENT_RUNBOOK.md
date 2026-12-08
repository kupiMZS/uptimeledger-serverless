# M03 — Controlled Deployment and Teardown Runbook

> Status: DRAFT — operational authorization pending.
>
> **NO DEPLOYMENT AUTHORIZED.**

## 1. Objective

Safely create, inspect, verify and remove the
disposable M03 infrastructure stack.

Stack: uptimeledger-m03-dev
Region: ap-south-1

This document is not permission to execute
AWS deployment operations.

## 2. Approved Resource Inventory

| Logical resource | AWS resource |
|---|---|
| MonitoringEventBus | EventBridge custom bus |
| ProcessingQueue | SQS standard queue |
| ProcessingDeadLetterQueue | SQS standard DLQ |
| MonitorStateTable | DynamoDB on-demand table |

**DynamoDB billing mode:** `PAY_PER_REQUEST`.
**Point-in-time recovery (PITR):** Disabled.

No IAM resources, Lambda functions, schedules
or event-processing rules are included.

## 3. Required Identity Preparation

Before any CloudFormation operation:

- Select an independently approved deployment identity
- Use temporary credentials
- Verify target account and Region
- Verify caller policy and trust relationships
- Verify the CloudFormation execution role exists
- Verify the execution role's effective permissions
- Verify no unrelated broad permissions apply
- Replace ACCOUNT_ID placeholders only in
  separately reviewed, approved IAM artifacts
- Retain the original DRAFT policies unchanged

The existing broadly privileged IAM user
must not be used to claim least privilege.

## 4. Authorization Gate

An authorized reviewer must explicitly approve:

- Target AWS account and Region
- Exact CloudFormation template revision
- IAM deployment role and execution role
- Expected four resources
- Estimated cost and cleanup plan
- Creating the proposed change set
- Executing the reviewed change set
- Rollback and deletion procedures

Without authorization, stop.

## 5. Predeployment Local Checks

- Git checkpoint and clean working tree
- Full unit and regression test suite
- Ruff lint and format
- CloudFormation lint for ap-south-1
- Template resource inventory
- IAM role and resource ARN restrictions
- DynamoDB PITR disabled
- No extra active workloads

Passing tests does not grant AWS authorization.

## 6. Controlled Change-Set Creation

After authorization, prepare an explicit
CloudFormation CreateChangeSet request.

Required fields:

- StackName: uptimeledger-m03-dev
- ChangeSetName: uptimeledger-m03-*
- ChangeSetType: CREATE for initial deployment
- ChangeSetType: UPDATE for an existing stack
- TemplateBody: reviewed m03-core.yaml
- RoleARN: approved M03 CloudFormation role
- ResourceTypes: exact three approved types
- Parameter: Environment=dev
- Region: ap-south-1

Do not specify Capabilities with ResourceTypes.

Do not use direct CreateStack or UpdateStack.

Creating a change set is an AWS write operation
and may create a pending stack record.

## 7. Change-Set Inspection

After authorized change-set creation:

- Wait for change-set processing to finish
- Inspect status and execution status
- Confirm all changes match approved scope
- Reject unexpected resource types
- Reject unapproved replacements
- Reject unexpected deletions
- Inspect costs, IAM role and stack tags
- Verify no PITR-enabling change
- Obtain explicit execution approval

A successful change-set creation is not
approval to execute it.

## 8. Execution and Verification

After explicit execution approval:

- Execute only the approved named change set
- Observe CloudFormation stack events
- Confirm expected final stack status
- Inspect the four actual resource identifiers
- Verify SQS encryption and DLQ redrive policy
- Verify DynamoDB billing and PITR settings
- Confirm no active recurring workloads
- Record actual AWS evidence
- Review cost and resource usage

Stop and investigate unexpected results.

## 9. Updates and Replacements

In-place updates are supported where approved.

Every update requires a reviewed change set.

Exact resource ARNs remain mandatory.

Any resource replacement with a new physical
name requires separate IAM review and approval.

No wildcard expansion is authorized.

## 10. Rollback and Failure Handling

- Record failing stack events
- Stop further changes
- Determine whether rollback is automatic
- Do not force-delete or bypass IAM controls
- Review recovery permissions and state
- Obtain approval before recovery operations
- Preserve failure evidence

CloudFormation recovery operations may require
additional permissions not in the current drafts.

## 11. Teardown

Once deletion is separately authorized:

- Verify the intended stack identity
- Verify no production data is present
- Use the exact approved stack and execution role
- Observe deletion until completion
- Confirm EventBridge bus is absent
- Confirm both SQS queues are absent
- Confirm DynamoDB table is absent
- Check for retained or orphaned resources
- Review residual billing and usage

IAM roles provisioned outside the stack
require a separate cleanup decision.

## 12. Evidence and Completion

Record:

- Authorized deployment decision
- Reviewed change-set details
- Stack events and outcomes
- Final resource verification
- Any failures and corrections
- Teardown evidence
- Cost findings
- SQA and milestone acceptance

A successful deployment alone does not
complete the M03 milestone.

## 13. Current Status

- Local infrastructure tests: passed
- Draft IAM review: completed locally
- CLI request structure: verified locally
- Dedicated identity: provisioned; console role switching verified
- Selected live caller authorization: verified
- Emergency recovery access controls: verified
- Complete effective permissions: not certified
- Actual deployment and recovery lifecycle: unverified
- Deployment: not started
- Teardown: not started
- Milestone acceptance: pending

**NO DEPLOYMENT AUTHORIZED.**

## Final Lifecycle Outcome

The approved M03 infrastructure was deployed,
inspected and removed on 2026-12-09.

All four resources reached CREATE_COMPLETE.
Live configuration verification passed 19/19 checks.
Teardown reached DELETE_COMPLETE and independent
residual-resource verification passed 5/5 checks.

Final local regression passed 96/96 tests.

Actual AWS charges remain unmeasured.

Earlier pending decisions and verification limitations
are preserved as historical records.

See [final live lifecycle evidence](evidence/LIVE_LIFECYCLE_VERIFICATION.md)
for results, timings and remaining limitations.

Technical acceptance passed. GitHub integration
remains pending.
