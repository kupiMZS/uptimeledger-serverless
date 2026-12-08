# M03 — STLC Offline Test Execution Report

> **Status:** Final offline and cloud lifecycle verification passed
>
> **Source commit:** `c25fed9`
>
> **AWS deployment:** Not performed

## 1. Purpose

Record actual verification results from the M03
CloudFormation infrastructure implementation.

Results are based on saved command outputs, not
estimated or expected outcomes.

## 2. Execution Summary

| Verification | Observed result |
|---|---|
| M03 automated tests | 15 passed |
| Existing M01 and M02 tests | 81 included in regression |
| Full regression | 96 passed |
| CloudFormation lint | Passed |
| Ruff lint | Passed |
| Ruff format check | Passed |
| Planned offline test groups mapped | 15 |
| Cloud tests TC-M3-17 through 20 | Not executed |
| AWS deployment | Not performed |

## 3. Individual Test Matrix

| Test ID | Scenario | Actual pytest node | Result |
|---|---|---|---|
| TC-M3-01 | CloudFormation template parses and validates offline | `tests/unit/test_m03_cloudformation.py::test_tc_m3_01_template_parses` | PASS |
| TC-M3-02 | Only approved resource types exist | `tests/unit/test_m03_cloudformation.py::test_tc_m3_02_only_approved_resources` | PASS |
| TC-M3-03 | Custom event bus is defined | `tests/unit/test_m03_cloudformation.py::test_tc_m3_03_custom_event_bus` | PASS |
| TC-M3-04 | Main SQS queue is defined | `tests/unit/test_m03_cloudformation.py::test_tc_m3_04_processing_queue` | PASS |
| TC-M3-05 | SQS dead-letter queue is defined | `tests/unit/test_m03_cloudformation.py::test_tc_m3_05_dead_letter_queue` | PASS |
| TC-M3-06 | Main queue references the correct DLQ | `tests/unit/test_m03_cloudformation.py::test_tc_m3_06_redrive_policy` | PASS |
| TC-M3-07 | Queue encryption is configured appropriately | `tests/unit/test_m03_cloudformation.py::test_tc_m3_07_queue_encryption` | PASS |
| TC-M3-08 | DynamoDB uses PAY_PER_REQUEST and monitor_id key | `tests/unit/test_m03_cloudformation.py::test_tc_m3_08_dynamodb_configuration` | PASS |
| TC-M3-09 | Required outputs are present without secrets | `tests/unit/test_m03_cloudformation.py::test_tc_m3_09_nonsensitive_outputs` | PASS |
| TC-M3-10 | Environment and stack naming are safe | `tests/unit/test_m03_cloudformation.py::test_tc_m3_10_environment_and_names` | PASS |
| TC-M3-11 | No schedules, Lambda or live event rules are defined | `tests/unit/test_m03_cloudformation.py::test_tc_m3_11_no_active_workloads` | PASS |
| TC-M3-12 | No public queue policies or wildcard IAM grants | `tests/unit/test_m03_cloudformation.py::test_tc_m3_12_no_public_permissions` | PASS |
| TC-M3-13 | Disposable teardown policies are documented | `tests/unit/test_m03_cloudformation.py::test_tc_m3_13_disposable_resources` | PASS |
| TC-M3-14 | Required tags and parameters are validated | `tests/unit/test_m03_cloudformation.py::test_tc_m3_14_resource_tags` | PASS |
| TC-M3-15 | No credentials or secrets are embedded | `tests/unit/test_m03_cloudformation.py::test_tc_m3_15_no_embedded_credentials` | PASS |

Each PASS result is recorded in
[pytest-m03.txt](evidence/pytest-m03.txt).

## 4. Whole-Project Quality Gate — TC-M3-16

The full regression suite completed with 96 passes.

The CloudFormation linter and Ruff checks exited
successfully.

Supporting evidence:

- [Full regression](evidence/pytest-regression.txt)
- [CloudFormation lint](evidence/cfn-lint.txt)
- [Ruff lint](evidence/ruff-lint.txt)
- [Ruff formatting](evidence/ruff-format.txt)
- [Environment](evidence/environment.txt)

## 5. Security Verification Boundary

The tests inspected resource definitions,
allowed types, encryption properties,
parameters, outputs and forbidden declarations.

They did not perform a live AWS security audit.

The credential test checks selected patterns.
It is not an exhaustive secret-scanning audit.

## 6. Cloud Verification Boundary

The CloudFormation linter used the us-east-1
resource specification for local validation.

This did not select the actual deployment Region.

No stack was created, updated or deleted.

Actual resource behavior, deployment IAM permissions,
quotas, deployment costs and cleanup are unverified.

## 7. Remaining STLC Activities

TC-M3-17 through TC-M3-20 remain unexecuted.

These cover deployment authorization, actual
resource verification, stack deletion,
residual resources and billing observations.

## 8. STLC Decision

**Offline implementation verification: PASS.**

**Cloud verification: NOT EXECUTED.**

**Full M03 milestone acceptance: PENDING.**

## 9. Supplementary AWS Predeployment Audit

Following offline SQA execution, a separate read-only
AWS audit was conducted in ap-south-1.

Observed results:

| Audit item | Observed result |
|---|---|
| CloudFormation stack lookup | NOT_FOUND |
| EventBridge bus lookup | NOT_FOUND |
| SQS processing queue lookup | NOT_FOUND |
| SQS dead-letter queue lookup | NOT_FOUND |
| DynamoDB state table lookup | NOT_FOUND |
| Previously denied read operations | Retest reached resource lookup |

The audit evidence is saved in
[predeployment-resource-audit-verified.json](evidence/predeployment-resource-audit-verified.json).

See the [IAM defect log](DEFECT_LOG.md) and
[evidence gallery](EVIDENCE_GALLERY.md).

This is supplementary predeployment evidence.
It does not add to the 15 executed M03 unit tests
or 96-test regression count.

TC-M3-17 through TC-M3-20 remain pending.
No stack has been deployed.

## 10. Mumbai Regional Predeployment Validation

After the original offline test run, the template
was validated specifically for ap-south-1.

Observed results:

| Check | Result |
|---|---|
| Regional cfn-lint | PASS |
| AWS CloudFormation ValidateTemplate | PASS |
| M03 unit tests | 15 passed |
| AWS infrastructure deployment | Not performed |

An initial command-line invocation failed because
the template path was interpreted as an additional
argument to the region option. The command was
corrected using the explicit `-t` template option.

Evidence:
- [Successful validation](evidence/predeployment-validation-mumbai.txt)
- [Failed command](evidence/predeployment-validation-mumbai-failed-command.txt)
- [Screenshot M03-20](evidence/screenshots/20-mumbai-cloudformation-validation.png)

These checks do not establish successful stack deployment
or authorize creating AWS resources.

**Cloud verification and M03 acceptance remain pending.**

## 11. Supplementary Emergency Recovery Security Testing

Verification date: 2026-12-08 UTC.

| Test group | Result |
|---|---|
| Recovery permission simulation and earlier STS checks | 41/41 expected decisions |
| Restricted session policy preflight | PASS |
| Temporary recovery role assumption | PASS |
| Exact recovery identity | PASS |
| Read-only stack inspection | PASS - NOT_FOUND |
| Existing session denial before expiration | PASS |
| New session denial after relocking | PASS |

The initial activation attempts exposed procedural
confirmation and trust-policy selection problems.

CloudTrail investigation and staged policy verification
supported the successful retest.

No CloudFormation mutations were performed.

These supplementary checks do not increase the
previously recorded automated regression count.

TC-M3-17 through TC-M3-20 remain pending.

Evidence: [Recovery security verification](evidence/RECOVERY_SECURITY_VERIFICATION.md).

**Full M03 acceptance remains pending.**

**NO DEPLOYMENT AUTHORIZED.**

## Final Cloud Lifecycle Test Results

Review date: 2026-12-09.

Earlier pending test statuses describe historical
offline and predeployment verification phases.

| Test case | Result | Evidence |
|---|---|---|
| TC-M3-17 | PASS | Account, identity and Region confirmed |
| TC-M3-18 | PASS | Exactly four expected resources deployed |
| TC-M3-19 | PASS | DELETE_COMPLETE observed |
| TC-M3-20 | PASS | Five residual checks passed; billing limitations recorded |

Final regression: 96/96 passed.

Live configuration checks: 19/19 passed.

Residual-resource checks: 5/5 passed.

See [live lifecycle evidence](evidence/LIVE_LIFECYCLE_VERIFICATION.md).

Technical acceptance passed for the approved scope.
GitHub CI and integration remain pending.
