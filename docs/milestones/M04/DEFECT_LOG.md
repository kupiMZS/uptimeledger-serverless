# M04 — Defect and Issue Log

## 1. Purpose

Record confirmed defects, their impact, resolution, and verification. Do not record speculative risks as confirmed defects.

## 2. Resolved implementation correction

| ID | Description | Resolution | Verification evidence |
|---|---|---|---|
| M04-DEF-001 | Processor batch handling previously used broad exception handling, which could hide unexpected programming errors as ordinary record failures. | Replaced it with explicit handling of `IncidentError`, `ConcurrentUpdateError`, and `StateStoreError`. | Historical processor retest: 24 passed; final full regression: 150 passed. |

## 3. Verification items

| ID | Item | Required action | Status |
|---|---|---|---|
| M04-VER-001 | Final full regression after adding M04 CloudFormation tests | Complete pytest regression | Completed — 150 passed |
| M04-VER-002 | Final M03 and M04 CloudFormation lint | Run cfn-lint against both templates | Completed — both passed |
| M04-VER-003 | Final Lambda artifact verification | Build package, inspect ZIP, verify checksum and isolated imports | Completed — all checks passed |
| M04-VER-004 | CI workflow coverage | Inspect GitHub Actions workflow for M04 test and infrastructure validation coverage | Completed — workflow definition verified; remote execution not yet evidenced |
| M04-VER-005 | Live event delivery and persistence | Perform only after separate deployment and test authorization | Not authorized/performed |

## 4. Verification evidence

Final offline verification:
- `evidence/FINAL_OFFLINE_VERIFICATION.log`
- `evidence/LAMBDA_PACKAGING_VERIFICATION.log`
- `evidence/ISOLATED_IMPORT_VERIFICATION.log`

Historical development evidence:
- `evidence/OFFLINE_VERIFICATION.log`

## 5. Defect policy

A test failure must be reproduced and recorded before being classified as a defect. Do not mark a defect resolved without a passing regression test.

Outstanding verification items are not automatically software defects.
