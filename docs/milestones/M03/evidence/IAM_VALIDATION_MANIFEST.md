# M03 IAM Validation Evidence Manifest

> Status: Local validation and selected live IAM checks completed
>
> AWS deployment remains unauthorized.

## Evidence Classification

| Evidence file | Outcome |
|---|---|
| iam-role-boundary-audit.txt | Completed preliminary static audit |
| iam-delete-stack-role-validation.txt | Initial failed JSON validation; retained for traceability |
| iam-delete-stack-role-revalidation.txt | Successful revalidation following formatting repair |
| iam-full-update-pitr-disabled-validation.txt | Interrupted before policy modification; not a passing test |
| iam-full-update-option-a-validation.txt | Successful Option A validation and regression |

## Verified Checkpoint

- M03 unit tests: 15 passed
- Full regression: 96 passed
- Regional CloudFormation lint: passed
- Ruff lint and formatting: passed
- Three IAM JSON documents: valid
- Exact M03 resource ARN scoping retained
- Tag-removal permissions restricted
- DynamoDB PITR update permission excluded
- No AWS changes performed by these validations

## Remaining Authorization Limitations

- Complete effective permissions and deployment lifecycle authorization remain unverified
- Existing broader IAM permissions require review
- CloudFormation create/update/delete lifecycle is untested
- Resource replacements require separate IAM review
- Backup and cost controls require deployment review

These records do not authorize IAM policy attachment,
stack creation, stack updates or resource deletion.

**NO DEPLOYMENT AUTHORIZED.**

## Live Caller Verification

Date: 2026-12-07.

| Evidence | Outcome |
|---|---|
| iam-live-caller-verification.txt | Eight live API checks and six negative checks passed |
| screenshots/iam/caller-policy-update-verified.png | Existing inline policy update confirmed |
| screenshots/iam/live-authorization-retest-verified.png | Successful eight-check retest |

Additional verified findings:

- Live revised policy contains ten statements.
- Original seven statements remain unchanged.
- Live policy matched the prepared revision.
- Dedicated assumed-role identity was verified.
- Selected out-of-scope operations were denied.
- Screenshot originals remain private.
- Published screenshot copies are redacted.

The live IAM policy correction was performed
separately from infrastructure deployment.

No CloudFormation infrastructure was created
by these verification operations.

**NO DEPLOYMENT AUTHORIZED.**
