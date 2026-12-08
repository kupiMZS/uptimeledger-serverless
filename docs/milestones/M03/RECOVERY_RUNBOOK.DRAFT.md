# M03 CloudFormation Recovery Runbook

## Document Control

| Field | Value |
|---|---|
| Milestone | M03 - AWS Core Infrastructure |
| Environment | Development |
| Stack | uptimeledger-m03-dev |
| Region | ap-south-1 |
| Date | 2026-12-09 |
| Status | Security drill verified |
| Authorization | NO-GO |

## 1. Purpose

This runbook defines the controlled recovery strategy
for failed CloudFormation operations.

Its objectives are to:

- Protect existing AWS infrastructure.
- Preserve least-privilege IAM boundaries.
- Prevent unauthorized recovery operations.
- Minimize unnecessary AWS costs.
- Maintain reproducible incident evidence.

This document does not authorize any AWS changes.

## 2. IAM Recovery Boundaries

The normal deployment architecture separates:

- MFA-protected IAM operator.
- Restricted CloudFormation deployer role.
- Dedicated CloudFormation execution role.

The existing draft policies do not grant the following
explicit recovery actions:

- cloudformation:RollbackStack
- cloudformation:ContinueUpdateRollback
- cloudformation:CancelUpdateStack

Local policy inspection does not establish effective
live AWS permissions.

Do not permanently expand the regular deployer role
solely to support exceptional recovery.

## 3. Initial Failure Response

If a CloudFormation operation fails:

1. Stop further deployment attempts.
2. Record the stack name, region, and status.
3. Collect stack events and failure reasons.
4. Identify affected resources.
5. Determine whether automatic rollback is active.
6. Assess remaining resources and cost exposure.
7. Obtain authorization before corrective changes.

Never retry blindly.

## 4. Recovery Decision Matrix

| Stack status | Required response |
|---|---|
| CREATE_FAILED | Inspect failure and preservation settings |
| ROLLBACK_IN_PROGRESS | Monitor rollback and collect evidence |
| ROLLBACK_COMPLETE | Review failure and authorize deletion |
| ROLLBACK_FAILED | Escalate for controlled recovery |
| UPDATE_FAILED | Assess applicable rollback options |
| UPDATE_ROLLBACK_IN_PROGRESS | Monitor rollback |
| UPDATE_ROLLBACK_COMPLETE | Verify resource consistency |
| UPDATE_ROLLBACK_FAILED | Evaluate ContinueUpdateRollback |
| DELETE_FAILED | Investigate dependencies and permissions |
| DELETE_COMPLETE | Verify resource cleanup |

Recovery actions depend on the actual stack state.

## 5. Emergency Recovery Authorization

Exceptional recovery requires a separately authorized
administrative or temporary recovery identity.

Before executing recovery:

1. Document the incident.
2. Identify the minimum necessary permissions.
3. Verify the exact target stack and region.
4. Review the CloudFormation service-role permissions.
5. Obtain explicit approval.
6. Establish MFA-protected recovery access.
7. Execute only the approved recovery action.
8. Record the operation result.
9. Restore locked trust, revoke recovery sessions, and verify access denial.
10. Verify infrastructure and cost exposure.

The emergency identity and access procedure must be
verified before deployment authorization.

## 6. Update Rollback Failure

For UPDATE_ROLLBACK_FAILED:

- Inspect the failed resource and stack events.
- Identify the underlying failure.
- Assess whether ContinueUpdateRollback is applicable.
- Obtain separate recovery authorization.
- Avoid skipping resources unless strictly necessary.
- Reconcile skipped or inconsistent resources before
  attempting another update.

Do not assume that retrying will resolve the failure.

## 7. Deletion Failure

For DELETE_FAILED:

- Identify resources that remain.
- Inspect resource dependencies.
- Review execution-role permissions.
- Assess potential charges from retained resources.
- Obtain approval before retrying deletion.
- Record any retained-resource exceptions.
- Verify that no unrelated resources are affected.

## 8. Cost Protection

During recovery:

- Do not create unnecessary replacement stacks.
- Do not create duplicate infrastructure blindly.
- Inspect residual chargeable resources.
- Avoid unapproved paid AWS services.
- Verify cleanup after incident resolution.
- Review billing again after reporting delays.

## 9. Evidence Requirements

Collect applicable evidence for:

- Initial stack failure status.
- CloudFormation failure events.
- Recovery authorization.
- Recovery operation result.
- Final stack status.
- Resource inventory after recovery.
- Cost and cleanup verification.

Store redacted screenshots under:

    docs/milestones/M03/evidence/screenshots/

Store command output and incident records under:

    docs/milestones/M03/evidence/

Never publish credentials or sensitive identifiers.

## 10. Recovery Incident Record

| Field | Recorded value |
|---|---|
| Incident identifier | Pending |
| Detection timestamp | Pending |
| Stack status | Pending |
| Failure reason | Pending |
| Affected resources | Pending |
| Required permissions | Pending |
| Authorized recovery identity | Pending |
| Approval | Pending |
| Recovery result | Pending |
| Cleanup verification | Pending |

No actual stack recovery incident has occurred. The security drill is documented separately.

## 11. References

- AWS CloudFormation stack failure options:
  https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-failure-options.html

- AWS CloudFormation update rollback recovery:
  https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html

- AWS CloudFormation service authorization:
  https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudformation.html

## 12. Final Readiness Decision

- Recovery procedure: documented and security-drill verified.
- Emergency recovery access: VERIFIED.
- Live rollback or cancellation operation: NOT PERFORMED.
- Deployment readiness: NO-GO.

**NO DEPLOYMENT AUTHORIZED.**

## 13. Verified Emergency Recovery Access

The dedicated `uptimeledger-m03-recovery` role is provisioned
with a locked-by-default trust policy.

The role is separate from the normal deployer and is restricted
to the M03 development stack in ap-south-1.

The policy templates are maintained under `infrastructure/iam/m03/`:

- `recovery.DRAFT.json`
- `recovery-trust-locked.DRAFT.json`
- `recovery-trust-active.DRAFT.json`

These are account-independent templates. Replace account and
timestamp placeholders only in private working copies.

### Controlled activation

1. Obtain explicit emergency recovery authorization.
2. Verify the administrator and operator identities.
3. Generate a fresh, approved UTC activation window.
4. Preserve the exact operator principal and MFA requirement.
5. Save and verify the active trust policy.
6. Assume the recovery role using the approved session scope.
7. Execute only the separately authorized operation.

### Mandatory cleanup

1. Restore the locked trust policy.
2. Revoke active recovery sessions.
3. Preserve the AWSRevokeOlderSessions revocation policy.
4. Verify that new role assumptions are denied.
5. Where a verified session exists, confirm that its previously
   permitted access is denied before natural expiration.

Complete cleanup even if activation or the recovery operation fails.
The activation window limits new assumptions but does not itself
revoke previously issued sessions.

### Security drill result

The read-only security drill completed successfully on
2026-12-08 UTC (2026-12-09 Bangladesh time).

Temporary role assumption, exact identity verification,
read-only stack inspection, relocking, session revocation
and subsequent access denial were verified.

Actual rollback and cancellation operations remain untested.
No CloudFormation infrastructure mutations were performed.

See the [recovery security verification report](evidence/RECOVERY_SECURITY_VERIFICATION.md) for details.

**NO DEPLOYMENT AUTHORIZED.**
