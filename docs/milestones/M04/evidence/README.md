# M04 Evidence Directory

This directory contains genuine local verification evidence for Milestone M04.

No mock screenshots or live AWS deployment evidence are included.

## 1. Terminal screenshots

| File | Evidence | Result |
|---|---|---|
| 01-full-pytest-summary.png | Full project regression | 150 passed |
| 02-ruff-check.png | Ruff lint | All checks passed |
| 03-ruff-format.png | Ruff formatting | 91 files formatted |
| 04-cloudformation-validation.png | M03 and M04 CloudFormation lint | Both passed |
| 05-m04-focused-tests.png | Processor, DynamoDB and M04 infrastructure tests | 54 passed |
| 06-lambda-package-verification-01.png | Lambda package build and archive creation | Passed |
| 06-lambda-package-verification-02.png | ZIP integrity and isolated imports | All checks passed |

Screenshots 02 and 03 are supplementary code-quality evidence.

## 2. Machine-readable verification logs

- FINAL_OFFLINE_VERIFICATION.log — Complete final offline verification.
- LAMBDA_ARTIFACT_VERIFICATION.log — Combined Lambda build, ZIP integrity, isolated imports and checksum.
- LAMBDA_PACKAGING_VERIFICATION.log — Earlier standalone packaging verification.
- ISOLATED_IMPORT_VERIFICATION.log — Independent isolated import verification.
- OFFLINE_VERIFICATION.log — Historical development checkpoint; not final acceptance evidence.

## 3. Live AWS evidence

LIVE_VERIFICATION.md records the live verification boundary.

No M04 live deployment, event delivery, Lambda execution or DynamoDB integration test is claimed.

Live evidence may only be added after separate explicit authorization.

## 4. Evidence integrity

Evidence must remain genuine and unaltered.

Record the original verification output, timestamp and artifact checksum where applicable.

Redact AWS account IDs and sensitive values before publishing evidence.


## GitHub CI Verification

- [CI verification record](CI_VERIFICATION.md)
- [Offline revalidation — 2026-12-26](OFFLINE_REVALIDATION_2026-12-26.md)

### Figure M04-07 — GitHub CI passed

![GitHub CI passed for pull request #9](07-github-ci-pr-9-passed.png)

## IAM Static Security Verification

- [IAM static verification record](IAM_STATIC_VERIFICATION.md)
