# M03 — Cloud Cost Review

> **Status:** Financial review and teardown complete; actual charges pending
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

## 12. Final Predeployment Financial Refresh

Date: 2026-12-09 (Bangladesh local time)

Status: Pricing reviewed; financial planning allowance approved.

Deployment remains unauthorized.

### 12.1 Current Billing and Promotional Credits

| Measurement | Observed value |
|---|---:|
| December estimated bill | USD 0.00 |
| Total promotional credits issued | USD 180.00 |
| Finalized credit consumption | USD 22.47 |
| Estimated total credit consumption | USD 30.64 |
| Estimated remaining credits | USD 149.36 |
| Remaining AWS Free Tier credit | USD 69.36 |
| Unused exploration credits | USD 80.00 |
| Active promotional credits | 5 |
| Credit expiration | 2027-09-21 |

All 13 displayed December service-level charges were USD 0.00.

The previous estimated remaining credit balance was USD 157.22.
The estimated balance has therefore decreased by USD 7.86.

These are account-level financial observations, not measured
M03 infrastructure charges.

The displayed monthly cost forecast was USD 4.96.
The displayed highest regional spend was USD 7.03.

The exact source and reconciliation of the regional spending
figure remain unresolved.

The December bill is provisional. Promotional credit consumption
does not establish that underlying AWS usage was free.

### 12.2 Promotional Credit Applicability

The AWS Free Tier credit applicable-products list includes:

- CloudWatch Events (historical EventBridge billing name)
- Amazon Simple Queue Service
- Amazon DynamoDB
- AWS CloudFormation

Credit availability does not guarantee that every future
charge will be covered.

### 12.3 Verified Mumbai Regional Pricing

Official AWS public pricing catalogs were retrieved on
2026-12-09 using the AWS Price List Bulk API.

All three regional catalogs were published on 2026-11-25.

| Billing unit | USD rate |
|---|---:|
| EventBridge Classic per million custom event units | 1.00 |
| SQS Standard per million requests | 0.40 |
| DynamoDB Standard per million read request units | 0.1425 |
| DynamoDB Standard per million write request units | 0.71 |
| DynamoDB Standard storage per GB-month beyond free allowance | 0.285 |

CloudFormation has no additional charge for native AWS
resource providers.

The template uses AWS::Events::EventBus, corresponding to
EventBridge Classic rather than the enhanced EventsV2 offering.

Both SQS queues use SQS-managed encryption.

DynamoDB uses on-demand billing and the default Standard
table class. Point-in-time recovery is disabled.

Pricing evidence:

- https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSEvents/20261125150123/ap-south-1/index.json
- https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSQueueService/20261125150123/ap-south-1/index.json
- https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonDynamoDB/20261125150209/ap-south-1/index.json
- https://aws.amazon.com/cloudformation/pricing/

### 12.4 Illustrative Incremental Cost Model

The controlled test scope in Section 10 remains unchanged.

The following hypothetical usage model does not rely on
promotional credits or free-tier allowances.

| Cost component | Illustrative usage | USD cost |
|---|---:|---:|
| EventBridge | 1000 event units | 0.0010000 |
| SQS | 1000 requests | 0.0004000 |
| DynamoDB reads | 1000 read units | 0.0001425 |
| DynamoDB writes | 1000 write units | 0.0007100 |
| DynamoDB storage | 1 GB for 2 hours | 0.0007917 |
| CloudFormation native provider | 1 stack | 0.0000000 |
| Total | | 0.0030442 |

Storage is estimated using a 720-hour month approximation.

The modeled usage volumes are illustrative assumptions,
not planned workloads or enforced maximum limits.

Actual planned application events, messages and item
writes remain zero.

Expected incremental cost is below USD 0.01 under the
stated assumptions.

This estimate is not a guaranteed upper bound.
Unexpected usage, additional account-level features,
deployment failures and delayed teardown may affect costs.

Actual M03 charges have not been measured.

### 12.5 Explicit Financial Planning Approval

On 2026-12-09, the user stated:

> I approve the proposed USD 0.10 incremental M03 spending
> allowance for financial planning only. Live deployment
> remains unauthorized.

The approved incremental allowance is USD 0.10 before credits.

The maximum planned test duration remains two hours.

The allowance is a financial planning constraint, not an
automatically enforced AWS spending cap.

Existing AWS Budgets configuration remains unchanged.
The current budget and alert status review is
recorded in Section 12.7.

### 12.6 Decision

Regional pricing review is complete.

The incremental financial planning allowance is approved.

Actual deployment costs remain unmeasured.
Live deployment and teardown require separate authorization.

**NO DEPLOYMENT AUTHORIZED.**


### 12.7 Current Budget Status

Review date: 2026-12-09 (Bangladesh local time).

| Budget | Limit | Recorded spend | Thresholds | Health |
|---|---:|---:|---|---|
| Monthly Cost Budget | USD 3.40 | USD 8.17 | Exceeded (3) | Healthy |
| Zero-Spend Budget | USD 1.00 | USD 0.00 | OK | Healthy |

Both existing budgets remain present and healthy.

The monthly cost budget exceeds its configured amount
by USD 4.77. All three thresholds are reported exceeded.

The USD 8.17 recorded spend matches the difference
between available and estimated remaining credits.

This is consistent with credit-offset account spending,
but does not independently establish the budget filters
or exact regional charge attribution.

Forecast values were not fully visible in the screenshot.
Actual email notification delivery was not independently
verified during this refresh.

The existing account-level budget overrun must be
considered in the final deployment authorization decision.

No M03 infrastructure has been deployed.

No budget configuration was changed.

The USD 0.10 incremental M03 planning allowance remains
separate from the existing account-level budgets.

Neither the allowance nor AWS budget alerts constitute
an automatically enforced spending cap.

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
