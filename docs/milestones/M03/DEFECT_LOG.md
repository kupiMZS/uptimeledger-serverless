# M03 — Defect and Corrective Action Log

## M03-IAM-001 — Read-Only Audit Permission Denial

| Field | Recorded finding |
|---|---|
| Category | IAM configuration / predeployment audit |
| Severity | Blocking for resource-name verification |
| Detection | Initial read-only AWS audit |
| Affected operations | `events:DescribeEventBus`, `dynamodb:DescribeTable` |
| Initial behavior | AccessDeniedException |
| Corrective action | Scoped inline read policy |
| Policy name | `UptimeLedgerM03ReadOnlyAudit` |
| Retest | ResourceNotFoundException for both services |
| Final inventory | Five NOT_FOUND results |
| Read-only defect status | Resolved |
| Deployment authorization | Not granted |

The AccessDenied results showed that effective read
permissions were insufficient at the initial audit.

After the inline policy was added, both operations
proceeded to resource lookup. This supports successful
correction of the scoped read-permission issue.

Further review of the existing broad IAM policies,
deployment permissions, budget controls and live
infrastructure security remains open.

Evidence:
- [Verified audit JSON](evidence/predeployment-resource-audit-verified.json)
- [Screenshot gallery](EVIDENCE_GALLERY.md)

## M03-IAM-002 — Dedicated Deployer Inspection Permission Denial

| Field | Recorded finding |
|---|---|
| Category | IAM authorization / dedicated deployer |
| Severity | Blocking for planned resource inspection |
| Detected | 2026-12-07 |
| Initial live checks | 5 passed, 2 failed |
| Failed operations | events:DescribeEventBus, dynamodb:DescribeTable |
| Root cause | Missing direct resource-inspection permissions |
| Corrective action | Three scoped statements added to caller policy |
| Original statements | 7 |
| Revised statements | 10 |
| Live policy comparison | Passed |
| Regression tests | 96 passed |
| Live API retest | 8 passed, 0 failed |
| Negative authorization | 6 passed, 0 failed |
| Targeted defect status | Resolved |
| Deployment authorization | Not granted |

The dedicated deployer previously lacked direct
inspection permissions that were available to the
CloudFormation execution role.

The correction grants five read-only actions:

- events:DescribeEventBus
- sqs:GetQueueUrl
- sqs:GetQueueAttributes
- dynamodb:DescribeTable
- dynamodb:DescribeContinuousBackups

The three new statements restrict access to the
four designated M03 resources in ap-south-1.

The original seven statements remain unchanged.

The corrected live inline policy was compared against
the prepared account-specific revision. All ten
statements matched.

Selected out-of-scope requests were denied.

NOT_FOUND responses do not universally establish
authorization or resource absence. Existing-resource
inspection and deployment lifecycle verification
remain outstanding.

Evidence:

- [Live caller verification](evidence/iam-live-caller-verification.txt)
- [Screenshot gallery](EVIDENCE_GALLERY.md)
- [IAM policy review](IAM_POLICY_REVIEW.md)

**NO DEPLOYMENT AUTHORIZED.**
