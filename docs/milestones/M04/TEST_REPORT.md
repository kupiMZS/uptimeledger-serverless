# M04 — Test Report

## 1. Report status

**Status:** Final offline verification passed.

**Verification date:** 2026-12-12

The final offline verification was executed against the M04 implementation and the complete project regression suite.

No live AWS deployment or integration testing is claimed.

## 2. Historical checkpoint

An earlier development checkpoint recorded:
- 40 focused processor and DynamoDB tests passed.
- 136 full regression tests passed.
- Ruff lint and formatting passed.
- uv lock verification passed.

These results are retained as historical development evidence and are superseded by the final verification below.

## 3. Final offline verification results

| Check | Final result | Evidence |
|---|---|---|
| Python runtime | Python 3.15.3 | FINAL_OFFLINE_VERIFICATION.log |
| Full pytest regression | 150 passed | FINAL_OFFLINE_VERIFICATION.log |
| Ruff lint | Passed | FINAL_OFFLINE_VERIFICATION.log |
| Ruff formatting | 91 files already formatted | FINAL_OFFLINE_VERIFICATION.log |
| uv lock verification | Passed | FINAL_OFFLINE_VERIFICATION.log |
| M03 CloudFormation lint | Passed | FINAL_OFFLINE_VERIFICATION.log |
| M04 CloudFormation lint | Passed | FINAL_OFFLINE_VERIFICATION.log |
| Lambda package build | Passed | FINAL_OFFLINE_VERIFICATION.log |
| ZIP integrity | Passed | FINAL_OFFLINE_VERIFICATION.log |
| SHA-256 verification | Passed | FINAL_OFFLINE_VERIFICATION.log |
| Isolated application imports | 6 passed | FINAL_OFFLINE_VERIFICATION.log |

## 4. Lambda packaging results

Deployment artifact: uptimeledger-m04-processor.zip

- Archive entries: 2,475
- Compressed size: 18,758,329 bytes
- Uncompressed size: 26,384,574 bytes

SHA-256:

ad9f3798c420058727c4b77e5f60fc7aef5a245a8242e54af84a2baf4158a2fb

The package was independently inspected and verified.

Application modules and runtime dependencies were successfully imported directly from the ZIP using Python isolated mode.

Additional evidence:
- LAMBDA_PACKAGING_VERIFICATION.log
- ISOLATED_IMPORT_VERIFICATION.log

## 5. Verification limitations

These results establish local implementation, regression, infrastructure-template, and packaging verification.

They do not establish:
- Successful AWS deployment.
- Live Lambda execution.
- EventBridge event delivery.
- SQS message consumption.
- DynamoDB persistence in AWS.
- Live retry or DLQ behavior.

Those activities require separate authorization and live verification evidence.

## 6. Final offline assessment

**Offline verification: PASSED.**

All recorded final offline checks completed successfully.

Live AWS integration verification remains outstanding.

Final milestone acceptance remains subject to documentation review, evidence review, and Git change review.

## 7. Live verification

**Not performed.**

Refer to evidence/LIVE_VERIFICATION.md.

No live AWS deployment or integration test is claimed.


## 8. Offline Revalidation

Revalidation date: 2026-12-26.

All local regression and infrastructure checks passed
again. The rebuilt Lambda ZIP matched the previously
recorded SHA-256 checksum exactly.

See:
[evidence/OFFLINE_REVALIDATION_2026-12-26.md](evidence/OFFLINE_REVALIDATION_2026-12-26.md).

Live AWS verification remains outstanding.


## 9. GitHub CI Verification

On 2026-12-26, the GitHub CI job for pull request #9
and implementation commit 1cee370 passed successfully.

See [CI verification evidence](evidence/CI_VERIFICATION.md).

Live AWS integration verification remains pending.

## 10. IAM Security Regression Verification

Date: 2026-12-26.

- Static IAM tests: 9/9 passed.
- Full regression: 159/159 passed.
- Ruff lint: passed.
- Ruff formatting: 96 files already formatted.
- M03 and M04 CloudFormation lint: passed.
- Processor permissions boundary: implemented.

See the [IAM static verification record](evidence/IAM_STATIC_VERIFICATION.md).

The earlier 150-test results remain historical evidence.
Live AWS verification remains pending.
