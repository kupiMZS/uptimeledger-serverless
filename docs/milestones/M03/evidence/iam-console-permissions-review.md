# M03 — IAM Console Permission Review

## Source

AWS IAM Console screenshots reviewed on
4 December 2026.

Account identifiers, usernames and access key
identifiers are deliberately excluded.

## Confirmed Findings

Identity type: IAM user.

Directly attached AWS managed policies:

- AmazonEC2FullAccess
- AmazonS3FullAccess
- AWSCloudFormationFullAccess

Inline policies:

- ReadUbuntuAMIParameter
- UptimeLedgerM03ReadOnlyAudit

Permissions boundary: Not configured.

Console access for inspected IAM user: Disabled.
Programmatic access: Active access key.

## CLI Inspection Results

- sts:GetCallerIdentity: SUCCESS
- iam:ListAttachedUserPolicies: AccessDenied
- iam:ListUserPolicies: AccessDenied
- iam:GetUser: AccessDenied
- iam:ListGroupsForUser: AccessDenied

## Outstanding Review

- IAM group membership
- Contents of both inline policies
- Exact effective permissions
- Applicable explicit Deny statements
- Organization-level restrictions, if any
- Dedicated least-privilege M03 deployment identity
- CloudFormation execution-role lifecycle compatibility

## Security Decision

Existing broad permissions must not be treated
as proof of least-privilege enforcement.

A dedicated deployment identity is preferred.

Do not remove existing permissions without
reviewing dependencies from other projects.

No IAM creation, attachment or deployment
is authorized by this review.

**NO DEPLOYMENT AUTHORIZED.**
