# M03 — Screenshot Evidence Gallery

> Screenshots supplement command logs and machine-readable
> verification. They do not replace those primary records.

## Figure M03-01 — Original IAM Permissions

IAM policy configuration before corrective action.

![Figure M03-01](evidence/screenshots/01-iam-permissions.png)

## Figure M03-02 — Scoped Read-Only IAM Policy

Inline policy listed after creation.

![Figure M03-02](evidence/screenshots/02-iam-readonly-policy.png)

## Figure M03-03 — IAM Permission Retest

EventBridge and DynamoDB lookups returning
ResourceNotFoundException after the policy update.

![Figure M03-03](evidence/screenshots/03-iam-access-verification.png)

## Figure M03-04 — Complete Resource-Name Audit

Five AWS lookups returning NOT_FOUND, with the
verified audit evidence path and PASS result.

![Figure M03-04](evidence/screenshots/04-predeployment-resource-audit.png)

## Evidence Boundary

These screenshots document predeployment inspection.

They do not establish that the CloudFormation resources
were created, that runtime tests passed, or that
cloud costs were zero.

## Billing and Existing Infrastructure Evidence

## Figure M03-05 — AWS billing overview

![Figure M03-05](evidence/screenshots/05-aws-billing-overview.png)

## Figure M03-06 — AWS promotional credit summary

![Figure M03-06](evidence/screenshots/06-aws-credit-summary.png)

## Figure M03-07 — AWS budget overview

![Figure M03-07](evidence/screenshots/07-aws-budget-overview.png)

## Figure M03-08 — AWS budget forecast

![Figure M03-08](evidence/screenshots/08-aws-budget-forecast.png)

## Figure M03-10 — Monthly budget alert thresholds

![Figure M03-10](evidence/screenshots/10-aws-budget-alert-configuration.png)

## Figure M03-11 — Account costs grouped by service

![Figure M03-11](evidence/screenshots/11-aws-cost-by-service.png)

## Figure M03-12 — Load balancer usage charges

![Figure M03-12](evidence/screenshots/12-aws-elb-cost-investigation.png)

## Figure M03-13 — Load balancer charges by Region

![Figure M03-13](evidence/screenshots/13-aws-elb-region.png)

## Figure M03-14 — Active Application Load Balancer

![Figure M03-14](evidence/screenshots/14-aws-active-load-balancer.png)

## Figure M03-15 — Empty target group verification

![Figure M03-15](evidence/screenshots/15-aws-alb-empty-target-group.png)

## Figure M03-16 — Auto Scaling group configuration

![Figure M03-16](evidence/screenshots/16-aws-asg-dependency-review.png)

## Figure M03-17 — Historical scaling activity

![Figure M03-17](evidence/screenshots/17-aws-asg-scaling-history.png)

## Figure M03-18 — Auto Scaling membership discrepancy

![Figure M03-18](evidence/screenshots/18-aws-asg-stale-membership.png)

## Figure M03-19 — Independent EC2 inventory

![Figure M03-19](evidence/screenshots/19-aws-ec2-inventory.png)

## Figure M03-20 — Mumbai Predeployment Validation

Regional CloudFormation lint, AWS template validation,
and 15 automated M03 tests passed.

![Figure M03-20](evidence/screenshots/20-mumbai-cloudformation-validation.png)

## M03 IAM Deployment Identity Evidence

### Figure M03-21 - Restricted operator dashboard

The restricted IAM operator encounters expected dashboard permission limitations.

![Figure M03-21](evidence/screenshots/operator-dashboard-access-denied.png)

### Figure M03-22 - Restricted operator policy access

The operator cannot list IAM policies.

![Figure M03-22](evidence/screenshots/iam/operator-listpolicies-denied.png)

### Figure M03-23 - Deployer role trust relationship

The deployer trust relationship requires MFA. Account identifiers are redacted.

![Figure M03-23](evidence/screenshots/iam/deployer-role-trust-verified.png)

### Figure M03-24 - Execution role policy attachment

The restricted infrastructure inline policy is attached to the execution role.

![Figure M03-24](evidence/screenshots/iam/execution-policy-attached.png)

### Figure M03-25 - Successful deployer role switching

The AWS Console shows the active M03 deployer role in Mumbai.

![Figure M03-25](evidence/screenshots/iam/deployer-role-switch-verified.png)

### Figure M03-26 - Wrong-region permission simulation

The IAM simulator denies ValidateTemplate for the supplied us-east-1 request context.

![Figure M03-26](evidence/screenshots/iam/validate-template-wrong-region-denied.png)

### Evidence limitations

These screenshots establish selected identity, policy-attachment and simulation observations.

They do not establish successful infrastructure deployment or complete effective IAM authorization.

**NO DEPLOYMENT AUTHORIZED.**

### Figure M03-27 - Live caller policy correction

The AWS Console confirms that the existing
UptimeLedgerM03DeployerCaller inline policy was updated.
The role displays one permissions policy.

![Figure M03-27](evidence/screenshots/iam/caller-policy-update-verified.png)

### Figure M03-28 - Live authorization retest

All eight live API checks returned their expected
results following the scoped caller-policy correction.

![Figure M03-28](evidence/screenshots/iam/live-authorization-retest-verified.png)

Account-specific identifiers and local terminal
identity information have been permanently redacted.
The bottom of Figure M03-28 is partially obscured
by redaction; the complete outcome is recorded in
the accompanying verification record.

These screenshots do not establish successful
infrastructure deployment or complete lifecycle
authorization.

**NO DEPLOYMENT AUTHORIZED.**

## M03 Emergency Recovery Security Evidence

### Figure M03-51 - Temporary recovery trust activation

The recovery trust policy permits the exact operator
during a restricted UTC window with MFA enforcement.

![Figure M03-51](evidence/screenshots/iam/recovery-active-trust-verified.png)

### Figure M03-52 - Recovery session revocation

The recovery role session revocation procedure completed.

![Figure M03-52](evidence/screenshots/iam/recovery-session-revocation-verified.png)

The operator confirmed the visual redaction of both images.
Original screenshots remain in the private evidence archive.

The accompanying live security drill verified denial
of previously permitted session access before expiration
and denial of new recovery role assumptions.

See [recovery security verification](evidence/RECOVERY_SECURITY_VERIFICATION.md).

These screenshots do not establish actual rollback
execution or successful infrastructure deployment.

**NO DEPLOYMENT AUTHORIZED.**
