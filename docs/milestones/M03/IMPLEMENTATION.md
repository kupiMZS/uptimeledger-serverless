# M03 — CloudFormation Implementation Report

> **Status:** Local and live infrastructure verification passed
>
> **Source commit:** `c25fed9`
>
> **Deployment status:** Not deployed

## 1. Objective

Implement UptimeLedger's first disposable AWS
infrastructure definition using CloudFormation.

This increment defines resources locally
without executing any AWS deployment.

## 2. Source Files

| File | Responsibility |
|---|---|
| `infrastructure/cloudformation/m03-core.yaml` | CloudFormation definition |
| `tests/unit/test_m03_cloudformation.py` | Structural security and configuration tests |
| `pyproject.toml` | Development dependencies |
| `uv.lock` | Locked dependencies |

## 3. Implemented Resource Definitions

~~~mermaid
flowchart TD
    CF["CloudFormation Template"]
    CF --> E["MonitoringEventBus"]
    CF --> Q["ProcessingQueue"]
    CF --> DLQ["ProcessingDeadLetterQueue"]
    CF --> D[("MonitorStateTable")]
    Q -->|"RedrivePolicy"| DLQ
    E -. "Future M04 routing" .-> Q
    Q -. "Future M04 consumer" .-> D
~~~

The dotted integrations do not exist yet.

## 4. EventBridge Custom Bus

Logical ID: `MonitoringEventBus`

Resource type: `AWS::Events::EventBus`

Its name is derived from the stack name.

It has project, milestone and environment tags.

M03 creates no routing rules, scheduled tasks
or event publishers.

## 5. Processing Queue

Logical ID: `ProcessingQueue`

The standard SQS queue uses:

- SQS-managed encryption
- Visibility timeout of 60 seconds
- Message retention of 345600 seconds
- A redrive policy with maxReceiveCount of 3

No application consumes messages in M03.

## 6. Dead-letter Queue

Logical ID: `ProcessingDeadLetterQueue`

The DLQ uses:

- SQS-managed encryption
- Message retention of 1209600 seconds
- A name derived from the stack name

The processing queue references its ARN
using CloudFormation Fn::GetAtt.

No live failed-message redrive was tested.

## 7. DynamoDB State Table

Logical ID: `MonitorStateTable`

The table defines:

- Partition key: monitor_id
- Key type: String
- Billing mode: PAY_PER_REQUEST
- Deletion protection: disabled
- Point-in-time recovery: disabled
- Default encryption at rest

This configuration is intended only for a
disposable development environment.

## 8. CloudFormation Parameters and Outputs

The Environment parameter accepts dev or test.

The outputs expose the event bus name and ARN,
both queue URLs and ARNs, and the table name and ARN.

No credential outputs are defined.

## 9. Resource Lifecycle

All four resources specify:

- DeletionPolicy: Delete
- UpdateReplacePolicy: Delete

This defines intended removal behavior.

Actual deletion and residual-resource checks
have not been performed.

## 10. Verification

Saved local evidence confirms:

- 15 M03 tests passed
- 96 full regression tests passed
- CloudFormation lint passed
- Ruff lint passed
- Ruff formatting passed

See [TEST_REPORT.md](TEST_REPORT.md).

## 11. Security and Cost Boundaries

No IAM roles, schedules, Lambda functions,
event rules or SNS notifications are included.

No AWS resources were provisioned during this increment.

Actual AWS costs were not measured.

## 12. Future Work

M04 will need to implement event routing,
processing logic, ordering controls, durable
state updates and concurrency protection.

Those functions are not provided by the
M03 CloudFormation definitions alone.

## 13. Implementation Decision

**Local implementation: VERIFIED.**

**Live infrastructure acceptance: PENDING.**

See the [Deployment Gate](DEPLOYMENT_GATE.md).

## 14. Predeployment AWS Verification

Following local implementation, the proposed names
were checked using read-only AWS CLI operations in
ap-south-1.

The initial EventBridge and DynamoDB checks were blocked
by IAM permissions. After a scoped read-only policy
was added, the verification succeeded.

All five planned stack/resource names returned NOT_FOUND.

The audit produced no infrastructure changes.

See:
- [Security review](SECURITY_REVIEW.md)
- [IAM defect log](DEFECT_LOG.md)
- [Evidence gallery](EVIDENCE_GALLERY.md)

The actual CloudFormation deployment and resource
validation remain pending explicit approval.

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
