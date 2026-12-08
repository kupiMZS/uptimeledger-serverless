# M03 — Deployment and Teardown Plan

> Status: DRAFT — not executed
>
> Region: ap-south-1
>
> Stack: uptimeledger-m03-dev

## 1. Purpose

Prepare a safe deployment lifecycle, validation
process and complete resource cleanup procedure.

## 2. Predeployment Checklist

- Verify AWS account and Mumbai Region
- Review current AWS pricing and budget safeguards
- Review deployment IAM permissions
- Confirm the intended resource inventory
- Validate CloudFormation template
- Record expected test workload and duration
- Review the proposed change set
- Obtain explicit deployment authorization

## 3. Planned Resource Inventory

| Resource | Name |
|---|---|
| EventBridge | uptimeledger-m03-dev-events |
| Processing SQS | uptimeledger-m03-dev-processing |
| Dead-letter SQS | uptimeledger-m03-dev-dlq |
| DynamoDB | uptimeledger-m03-dev-monitor-state |

All four resources define DeletionPolicy: Delete
and UpdateReplacePolicy: Delete.

DynamoDB deletion protection and point-in-time
recovery are disabled for disposable development.

## 4. Live Verification After Approval

1. Verify CloudFormation CREATE_COMPLETE
2. Record actual stack and resource IDs
3. Inspect the custom EventBridge bus
4. Verify both encrypted SQS queues
5. Verify SQS redrive and dead-letter settings
6. Verify DynamoDB partition key and billing mode
7. Confirm no unapproved resources were created
8. Save terminal and AWS Console evidence

## 5. Planned Teardown

Only after separate approval, the intended
AWS CLI operations would be:

~~~bash
aws cloudformation delete-stack \
  --stack-name uptimeledger-m03-dev \
  --role-arn "${EXECUTION_ROLE_ARN:?Approved role ARN required}" \
  --region ap-south-1 \
  --profile uptimeledger-m03-deployer

aws cloudformation wait stack-delete-complete \
  --stack-name uptimeledger-m03-dev \
  --region ap-south-1 \
  --profile uptimeledger-m03-deployer
~~~

These lines document the intended operations.
They are not authorized commands for execution now.

## 6. Residual Resource Audit

After approved deletion, independently verify:

- CloudFormation stack status
- EventBridge bus absence
- Processing SQS queue absence
- Dead-letter SQS queue absence
- DynamoDB table absence

Do not interpret AccessDenied as proof of absence.

Any separately created IAM execution role
requires its own lifecycle and cleanup review.

## 7. Failure Handling

For failed creation or deletion:

- Inspect CloudFormation events
- Identify the failing logical resource
- Inspect remaining AWS resources
- Record the actual failure
- Avoid broad permission changes or forced cleanup
- Obtain approval before manual remediation

Never touch unrelated ALB, ASG or EC2 resources.

## 8. Decision

Live tests and teardown have not been executed.

**NO DEPLOYMENT AUTHORIZED.**

## 9. Execution Role Requirement

The restricted caller policy requires the approved
CloudFormation execution role for stack deletion.

Before any authorized teardown, verify the actual
stack identity, account, region and execution role.

The deletion request must explicitly include:

    --role-arn "$EXECUTION_ROLE_ARN"

The variable must resolve to the approved
uptimeledger-m03-cfn-execution role ARN.

The illustrative deletion command in Section 5
includes the required execution-role parameter
and dedicated deployment profile.

The EXECUTION_ROLE_ARN variable must be populated
and independently verified before authorized use.

Use the controlled deployment runbook and the
[recovery runbook](RECOVERY_RUNBOOK.DRAFT.md)
when reviewing authorization and failure handling.

Do not execute deletion until separately approved.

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
