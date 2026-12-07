# M03 — Cloud Cost Review

> **Status:** Local template verified; cloud cost review pending
>
> **Deployment:** Not performed
>
> **Observed M03 cloud charges:** Not measured

## 1. Planned Resource Inventory

| Resource | Potential cost driver |
|---|---|
| EventBridge bus | Event publishing and routing |
| SQS processing queue | Queue requests and data transfer |
| SQS dead-letter queue | Queue requests and storage |
| DynamoDB table | Reads, writes, storage and features |

The actual charges depend on use, Region,
applicable credits and current AWS pricing.

No specific dollar estimate is approved yet.

## 2. Cost Safety Rules

- Do not deploy before the deployment gate.
- Avoid unnecessary paid supporting resources.
- Do not create continuous schedules.
- Do not assume Free Tier means zero charges.
- Prefer a small disposable single-Region design.
- Record the actual resource list.
- Tear down the test stack after verification.
- Audit for residual resources.

## 3. Budget Alerts

An AWS budget alert is monitoring, not a
guaranteed hard spending cap.

Account settings and alert delivery must
be reviewed before live deployment.

## 4. Deployment Cost Gate

Before live deployment, record:

- Confirmed account identity
- Intended Region
- Resource and pricing review
- Billing visibility
- Existing account budget/alert status
- Expected test duration and activity
- Stack name and tags
- Planned cleanup commands
- Explicit approval for the live test

## 5. Teardown Requirement

A CloudFormation stack deletion request is
not sufficient proof of complete cleanup.

Inspect final stack status and identify
remaining or retained resources.

## 6. Cost Assessment

**No M03 cloud cost is claimed or measured.**

No M03 resources have been deployed. Read-only AWS CLI
predeployment checks were performed in ap-south-1.

## 7. References

- [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [CloudFormation DeletionPolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html)

## 8. Predeployment Audit Cost Boundary

The verified read-only audit did not create, modify
or delete M03 AWS resources.

It does not prove that the AWS account has no other
charges or that the proposed stack will be free.

Before deployment, the actual billing configuration,
alerts, current pricing, expected usage and teardown
procedure must still be reviewed.

**Cost authorization remains pending.**

## 9. Verified AWS Account Cost Investigation

### 9.1 Scope

On 2026-12-02, the existing AWS account was inspected
before any UptimeLedger M03 deployment.

These findings concern pre-existing AWS resources.
They are not evidence of M03 infrastructure charges.

### 9.2 Billing Baseline

AWS Console observations:

| Measurement | Observed value |
|---|---|
| November 2026 cost before credits | USD 13.86 |
| Early December 2026 cost before credits | USD 0.31 |
| Selected-period total before credits | USD 14.18 |
| Estimated remaining AWS credits | USD 157.22 |
| Active AWS budgets | 2 |
| Monthly cost budget | USD 3.40 |
| Monthly budget forecast | USD 33.36 |
| Budget notification recipient | Active (legacy) |

AWS Billing Home displayed a different forecast of
USD 23.86. These forecasts were observed in different
views and are not treated as actual charges.

Displayed totals may differ slightly due to rounding.

### 9.3 Budget Notification Assessment

The monthly cost budget has three alerts:

- Actual spending greater than 85%: not exceeded
- Forecasted spending greater than 100%: exceeded
- Actual spending greater than 100%: not exceeded

The existing notification recipient was listed as
Active (legacy).

No automatic budget action was observed in the
reviewed alert configuration.

A budget alert is not a hard spending cap.

### 9.4 Service-Level Cost Investigation

Cost Explorer was configured to exclude Credit and
group charges by Service.

Major charges in the selected period:

| Service | Displayed cost (USD) |
|---|---:|
| Elastic Load Balancing | 3.44 |
| EC2 Instances | 3.44 |
| VPC | 3.00 |
| EC2-Other | 2.93 |
| Key Management Service | 1.25 |
| S3 | 0.11 |

These figures describe historical account-level
charges, not charges produced by UptimeLedger M03.

### 9.5 Existing Load Balancer

Read-only AWS inspection identified an existing
Application Load Balancer:

- Name: ubuntu-machine-group-1
- Region: ap-south-1
- State: Active
- Scheme: Internet-facing
- HTTP listener: Port 80
- Target group: ubuntu-machine-group-1
- Registered target count: 0

Cost Explorer reported APS3-LoadBalancerUsage
in the Mumbai Region.

The investigation did not establish resource-level
attribution for the entire historical ELB amount.

### 9.6 Auto Scaling Dependency

The existing Auto Scaling group ubuntu-machine-group
references the load balancer's target group.

Observed configuration:

- Minimum capacity: 1
- Desired capacity: 1
- Maximum capacity: 5
- Health-check type: ELB

The following processes were suspended:

- Launch
- HealthCheck
- ReplaceUnhealthy

Auto Scaling reported an instance as InService and
Healthy, but an EC2 lookup returned
InvalidInstanceID.NotFound for that instance.

A separate EC2 inventory returned no running instances
in Mumbai and two stopped instances.

This is an unresolved account-level configuration
inconsistency. The historical scaling log also
recorded launches, terminations and health-related
instance replacement activity.

### 9.7 Security and Cost Decision

No existing load balancer, EC2 instance, Auto Scaling
group, or other AWS resource was deleted or modified
during this investigation.

Ownership and permission to remove the existing
environment remain unconfirmed.

The old environment should be investigated separately
before any cleanup action.

The M03 deployment requires its own:

- Current service-pricing review
- Expected workload and spending assessment
- Deployment IAM permission review
- Change set inspection
- Teardown and residual-resource verification plan
- Explicit deployment authorization

**M03 DEPLOYMENT REMAINS BLOCKED.**

## 10. Proposed M03 Controlled Test Budget

> Status: PROPOSED — not authorized

### 10.1 Test Scope

| Setting | Proposed limit |
|---|---|
| AWS Region | ap-south-1 |
| Stack | uptimeledger-m03-dev |
| Native resources | 4 |
| Maximum planned duration | 2 hours |
| Application event publishing | 0 events |
| Application SQS messages | 0 |
| DynamoDB application item writes | 0 |
| Scheduled workloads | None |
| Continuous traffic generation | None |

The test will create, inspect and remove the four
CloudFormation resources.

Control-plane and inspection API calls may still
generate billable usage.

### 10.2 Pricing Model

| Service | Relevant charge drivers |
|---|---|
| CloudFormation | No additional native AWS resource-provider charge |
| EventBridge Classic | Published events and applicable features |
| SQS Standard | API requests and applicable data transfer |
| DynamoDB On-demand | Read/write units, storage and optional features |

No paid monitoring, backups or additional
infrastructure are authorized by this proposal.

### 10.3 Pricing Verification Required

Before approval, confirm:

- Mumbai-specific applicable unit prices
- Whether the proposed EventBridge resource is Classic
- Remaining account-level SQS Free Tier allowance
- DynamoDB table class and storage assumptions
- Promotional-credit applicability and expiration
- Existing account spending and budget alerts
- An acceptable incremental-spending allowance

No numerical AWS charge estimate has been approved.

### 10.4 Execution Constraints

- One temporary stack only
- No application messages or event publishing
- No scheduled jobs or continuous workloads
- Manual supervision throughout the live test
- No unrelated resource modifications
- Stack teardown after approved verification
- Independent residual-resource audit
- Billing review after the test

The two-hour limit is a planning target,
not an automated shutdown mechanism.

### 10.5 Decision

Cost review is partially complete.

Regional prices, account-level allowances and
the incremental-spending allowance require final review.

**NO DEPLOYMENT AUTHORIZED.**

### 10.6 Pricing References

- https://aws.amazon.com/cloudformation/pricing/
- https://aws.amazon.com/eventbridge/pricing/
- https://aws.amazon.com/sqs/pricing/
- https://aws.amazon.com/dynamodb/pricing/

## 11. Subsequent Cost Cleanup

The 2026-12-07 cost cleanup review records the
authorized retirement of the previously unused
Application Load Balancer.

See:

- [AWS Cost Cleanup Review](evidence/AWS_COST_CLEANUP_REVIEW.md)

The earlier investigation remains preserved as
historical evidence.

Two stopped EC2 instances and 38 GiB of provisioned
EBS storage were still recorded after the cleanup.

Current pricing, credit applicability, billing
visibility and the incremental M03 spending
allowance require final confirmation.

**NO DEPLOYMENT AUTHORIZED.**
