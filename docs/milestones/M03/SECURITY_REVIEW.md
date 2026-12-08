# M03 — Security Review and Threat Model

> **Status:** Selected live security controls and normal lifecycle verified

## 1. Scope

Review the infrastructure template and potential
permissions before any AWS resources are created.

## 2. Threats and Planned Controls

| Risk | Planned control |
|---|---|
| Wrong AWS account | Verify identity before deployment |
| Wrong AWS Region | Explicitly select and verify Region |
| Public resource access | No public queue policies |
| Broad IAM permissions | No wildcard administrator grants |
| Secret exposure | No credentials in Git or outputs |
| Unencrypted messages | SQS-managed encryption |
| Excessive resource creation | Allowlist resource types |
| Message loss | SQS redrive policy and DLQ |
| Failed deletion | Resource inventory after teardown |
| Unapproved runtime traffic | No scheduler, rule or Lambda in M03 |

## 3. Identity and Access

M03 offline template validation did not require AWS credentials. Later read-only predeployment checks used the configured AWS CLI identity.

Before any deployment, document the intended
principal and minimum required CloudFormation
and underlying service permissions.

Never paste AWS access keys into chat or Git.

## 4. SQS and EventBridge Permissions

M03 does not connect the event bus to SQS.

A future event-routing rule will require
the appropriate target permissions.

M04 must verify that policy separately.

## 5. Data and Encryption

Queue messages should use encryption at rest.

DynamoDB encryption controls must be reviewed.

The M03 test table must not contain confidential
production data.

## 6. Residual Risk

Local validation does not establish cloud security.

Scoped read-only access and the proposed resource-name inventory were verified. Full IAM policy evaluation, deployment authorization, deployed resource settings, runtime behavior and teardown remain unverified.

## 7. Assessment

Security planning is documented.

Selected template-level security checks passed offline. Live AWS security verification remains pending.

## 8. IAM Access Finding and Retest

The initial predeployment audit encountered AccessDenied
responses for `events:DescribeEventBus` and
`dynamodb:DescribeTable`.

An inline policy named `UptimeLedgerM03ReadOnlyAudit`
was subsequently attached for the two scoped read actions.

Both follow-up API calls returned ResourceNotFoundException,
rather than AccessDeniedException.

A complete read-only audit then returned NOT_FOUND for:

1. CloudFormation stack
2. EventBridge event bus
3. SQS processing queue
4. SQS dead-letter queue
5. DynamoDB monitor-state table

The IAM screenshot also showed existing broad
AWS-managed policies, including AmazonEC2FullAccess,
AmazonS3FullAccess and AWSCloudFormationFullAccess.

These existing permissions require further least-privilege
review before any deployment. The new read-only policy
does not constitute deployment authorization.

Evidence:
- [IAM defect and corrective action](DEFECT_LOG.md)
- [Screenshot evidence gallery](EVIDENCE_GALLERY.md)
- [Verified AWS inventory](evidence/predeployment-resource-audit-verified.json)

**Deployed-resource security verification remains pending.**

## 9. IAM Policy Inventory Access Limitation

During the predeployment IAM review, the AWS CLI
operation `iam:ListAttachedUserPolicies` returned
AccessDenied because no identity-based policy allowed
the operation.

The script stopped before attempting
`iam:ListUserPolicies`.

Previously captured IAM Console evidence shows the
directly attached policies and inline policies visible
at the time of inspection. This does not constitute
a complete effective-permissions evaluation.

No additional IAM permission was granted solely
to resolve this inventory limitation.

Further review is required before deployment,
including the actual CloudFormation execution
permissions and underlying service permissions.

**Deployment authorization remains blocked.**

## 10. Verified IAM and Emergency Recovery Controls

Verification completed on 2026-12-08 UTC
(2026-12-09 Bangladesh time).

The dedicated M03 operator, deployer, execution role and
emergency recovery role separate administrative,
deployment and exceptional recovery responsibilities.

Verified controls include:

- Restricted operator and deployer identities.
- Scoped live resource inspection permissions.
- Selected positive and negative authorization decisions.
- Locked-by-default emergency recovery trust.
- MFA-protected, time-limited recovery activation.
- Successful restricted recovery role assumption.
- Read-only CloudFormation stack inspection.
- Restoration of locked recovery trust.
- Existing session access denial before expiration.
- New recovery session assumption denial.

Earlier sections retain historical security findings.

Actual infrastructure deployment, resource configuration,
rollback execution and teardown remain unverified.

See [recovery security verification](evidence/RECOVERY_SECURITY_VERIFICATION.md).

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
