# M03 — IAM Deployment Plan

> Status: DRAFT — not approved
>
> Region: ap-south-1
>
> Stack: uptimeledger-m03-dev

## 1. Objective

Use least-privilege access for the deployment of
UptimeLedger's four core AWS resources.

## 2. Resource Scope

- MonitoringEventBus — AWS::Events::EventBus
- ProcessingQueue — AWS::SQS::Queue
- ProcessingDeadLetterQueue — AWS::SQS::Queue
- MonitorStateTable — AWS::DynamoDB::Table

No Lambda functions, schedules, routing rules,
or IAM roles are defined in the M03 template.

## 3. Proposed Execution Model

A deployment initiator would manage only the
approved CloudFormation stack and change sets.

A dedicated CloudFormation execution role is proposed:

- Role: uptimeledger-m03-cfn-execution
- Trusted service: cloudformation.amazonaws.com
- Region: ap-south-1
- Scope: Only approved M03 resources

The initiating identity would need restricted
CloudFormation permissions and iam:PassRole if
this service-role model is adopted.

No role has been created.

IAM roles are global AWS identities, not Region-specific
resources. The execution policy should restrict applicable
service operations to ap-south-1.

CloudFormation can continue using an assigned execution
role for later stack operations. Therefore, permissions
to operate the stack must also be strictly controlled.


## 4. Candidate Permissions

| Service | Operations to review |
|---|---|
| CloudFormation | Change sets, stack inspection, creation and deletion |
| EventBridge | Create, describe, tag and delete event bus |
| SQS | Create, inspect, configure, tag and delete queues |
| DynamoDB | Create, describe, tag, update recovery settings and delete table |
| IAM | PassRole restricted to the execution role |

This is not a final IAM policy.

Exact AWS actions, resource-level restrictions,
CloudFormation tagging requirements, execution-role
trust conditions and effective permissions require
further review.

## 5. Security Considerations

- Verify AWS account and Region
- Limit resource names and ARN patterns
- Avoid AdministratorAccess
- Review existing broad managed IAM policies
- Review applicable permission boundaries and denies
- Inspect CloudFormation change sets before execution
- Do not expose AWS credentials
- Require separate approval for IAM changes

## 6. Current Finding

The existing IAM user has broad managed policies.

iam:ListAttachedUserPolicies returned AccessDenied.

Effective deployment permissions are not fully verified.

## 7. Decision

IAM policy design and review remain pending.

**NO DEPLOYMENT AUTHORIZED.**
