# M04 IAM Deployment Plan

## Document Control

| Field | Value |
|---|---|
| Date | 2026-12-26 |
| Status | DRAFT |
| Region | ap-south-1 |
| Environment | dev |
| Stack | uptimeledger-m04-dev |
| Authorization | NO-GO |

## Identity Architecture

- Reuse the existing MFA-protected operator, subject
  to successful live identity and authorization checks.
- Preserve the existing M03 deployment roles unchanged.
- Prepare a dedicated M04 deployer role.
- Prepare a dedicated M04 CloudFormation execution role.
- Create the processor runtime role only through the
  separately authorized M04 CloudFormation deployment.

## Proposed Role Names

- uptimeledger-m04-deployer
- uptimeledger-m04-cfn-execution
- uptimeledger-m04-dev-processor-role

## Permission Design Requirements

- Scope CloudFormation operations to the approved M04 stack.
- Restrict PassRole to the intended roles and services.
- Restrict infrastructure operations to M04 resources.
- Review permissions for creating the Lambda runtime role.
- Review privilege escalation and permissions boundaries.
- Restrict artifact access to the approved S3 object.
- Separately review controlled event publication permissions.
- Review exceptional recovery permissions before deployment.
- Do not grant unrestricted administrative access.

## Artifact Storage

The Lambda artifact bucket and exact object key remain
pending final selection and review.

The intended object-key design is content-addressed
using the verified Lambda ZIP SHA-256 checksum.

Artifact upload, bucket creation and artifact deletion
require separate authorization.

## Current Status

- Existing M03 policy drafts reviewed.
- AWS authentication currently unavailable.
- Initial M04 trust policy drafts prepared locally.
- M04 caller permission policies drafted locally.
- M04 execution permission policy drafted locally.
- Effective live IAM permissions not verified.

**NO M04 DEPLOYMENT AUTHORIZED.**


## Processor Permissions Boundary

A dedicated customer-managed permissions boundary is
proposed for the M04 Lambda execution role.

Policy name:

    uptimeledger-m04-dev-processor-boundary

The boundary limits identity-based permissions to
the M04 processing queue, monitor-state table and
processor log streams.

The boundary must be provisioned and independently
reviewed before stack creation.

The CloudFormation execution policy must require
the exact approved boundary when creating the
processor role.

The execution identity must not be able to modify
the boundary policy or remove the boundary.

The managed boundary policy is outside the stack
and requires separate lifecycle authorization.

**NO M04 DEPLOYMENT AUTHORIZED.**


## Static Verification and Recovery Requirements

All 13 policy drafts passed JSON validation.

Nine static IAM regression tests passed, including
stage separation, MFA trust, runtime boundary consistency,
artifact permission separation and publisher restrictions.

The complete project regression suite passed 159/159.

The M03 recovery procedure may be used as a procedural
reference, but its existing permissions do not authorize
recovery operations against M04.

Before deployment, establish a reviewed administrative
recovery route for the exact M04 stack. Exceptional
mutations require separate approval.

AWS semantic policy validation and effective live
permission tests remain outstanding.

**NO M04 DEPLOYMENT AUTHORIZED.**
