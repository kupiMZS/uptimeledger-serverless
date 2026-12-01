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
