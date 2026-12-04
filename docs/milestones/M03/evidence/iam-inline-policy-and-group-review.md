# M03 — IAM Inline Policy and Group Review

## Source

IAM Console screenshot and inline policy JSON
provided on 4 December 2026.

No IAM credentials or account identifiers recorded.

## IAM Group Membership

The IAM Console Groups tab explicitly reports
that the inspected IAM user belongs to no groups.

Result: No IAM group membership.

## Inline Policy JSON — As Supplied

Two policy names were supplied:

- UptimeLedgerM03ReadOnlyAudit
- ReadUbuntuAMIParameter

The JSON labeled UptimeLedgerM03ReadOnlyAudit
contains:

- ssm:GetParameters
- A resource scoped to an Ubuntu 24.04 AMI
  parameter in us-east-1

The JSON labeled ReadUbuntuAMIParameter
contains:

- events:DescribeEventBus
- dynamodb:DescribeTable
- Two exact M03 resources in ap-south-1

## Policy Name Mapping Discrepancy

The JSON contents appear reversed relative
to their supplied policy names.

The policy-name-to-document association
requires independent console verification.

The contents are valid examples of narrowly
scoped read permissions regardless of naming.

Neither supplied JSON document grants
IAM user policy-inventory operations.

## Existing Identity Restrictions

IAM group membership: None.

Permissions boundary: Not configured.

Direct AWS managed policies previously confirmed:

- AmazonEC2FullAccess
- AmazonS3FullAccess
- AWSCloudFormationFullAccess

These policies create a least-privilege concern
for the existing deployment identity.

## Next Security Review

- Verify inline policy name/document mapping
- Review actual effective permissions
- Evaluate dedicated deployment identity
- Review CloudFormation execution-role trust
- Check compatibility of change-set lifecycle
- Preserve cost and teardown safeguards

No AWS IAM permissions have been modified.

**NO DEPLOYMENT AUTHORIZED.**
