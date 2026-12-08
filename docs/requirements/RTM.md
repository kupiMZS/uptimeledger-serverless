# UptimeLedger — Requirements Traceability Matrix

## M01: Local HTTP Monitoring Engine

**Requirements baseline:** [SRS](SRS.md)
**Actual execution:** [M01 Test Report](../milestones/M01/TEST_REPORT.md)
**Evidence captured:** December 1, 2026

### Functional requirements

| Requirement | Source | Test case IDs | Assessment |
|---|---|---|---|
| FR-M1-01 HTTP monitoring | [`checker.py`](../../src/uptimeledger/checker.py) | TC-M1-01, 02, 09 | Passed |
| FR-M1-02 Response measurement | `CheckResult` and checker | TC-M1-08, 09; live JSON | Passed for tested paths |
| FR-M1-03 HTTP health classification | `check_endpoint()` | TC-M1-01, 02, 03, 09 | Passed |
| FR-M1-04 Failure handling | `check_endpoint()` | TC-M1-04, 05, 10 | Passed |
| FR-M1-05 Structured CLI JSON | [`cli.py`](../../src/uptimeledger/cli.py) | TC-M1-11, 12, 13 | Passed |
| FR-M1-06 Local URL and input restrictions | Checker and CLI | TC-M1-06, 07, 13 | Passed for tested inputs |

### Nonfunctional requirements

| Requirement | Verification evidence | Assessment |
|---|---|---|
| NFR-M1-01 Offline unit tests | HTTPX MockTransport and local pytest suite | Passed within controlled test environment |
| NFR-M1-02 Code quality | [`ruff-lint.txt`](../milestones/M01/evidence/ruff-lint.txt), [`ruff-format.txt`](../milestones/M01/evidence/ruff-format.txt) | Passed |
| NFR-M1-03 Reproducible dependency definition | `pyproject.toml`, `uv.lock`, recorded environment | Files present; independent clean-machine setup not established |
| NFR-M1-04 Local-only scope and credential policy | Loopback URL implementation, no M01 AWS deployment | Implemented by design; AWS account inventory and exhaustive secret audit not performed |

### Test case mapping

- **TC-M1-01 to TC-M1-08:** Checker unit behaviors.
- **TC-M1-09 to TC-M1-11:** Real local integration and CLI subprocess behaviors.
- **TC-M1-12 to TC-M1-13:** CLI unit behavior and error handling.
- **TC-M1-14:** Package import smoke test.

All 25 recorded pytest case instances map to these 14 scenario groups.

### Evidence and limitations

- [Raw pytest execution](../milestones/M01/evidence/pytest-results.txt)
- [Four local demonstration observations](../milestones/M01/evidence/local-demo-results.json)
- [Detailed test and STLC closure report](../milestones/M01/TEST_REPORT.md)
- [M01 acceptance decision](../milestones/M01/COMPLETION_REPORT.md)

No formal branch-coverage percentage, CI workflow result, production HTTPS
deployment, complete SSRF assessment, or AWS billing audit is claimed.

---

## M02 — Verified Requirements Traceability

**Status:** Completed for local M02 scope; merged in PR #6 (`7855e56`).

**Technical evidence date:** December 1, 2026.

## Functional Requirements

| Requirement | Test groups | Verification |
|---|---|---|
| FR-M2-01 Observation contract | TC-M2-16 through 21 | Passed |
| FR-M2-02 State model | TC-M2-01 through 09 | Passed |
| FR-M2-03 Failure confirmation | TC-M2-02, 03, 04, 06, 24 | Passed |
| FR-M2-04 Recovery confirmation | TC-M2-05, 07, 08, 24 | Passed |
| FR-M2-05 Interrupted recovery | TC-M2-09, 25, 26 | Passed |
| FR-M2-06 Duplicate protection | TC-M2-10, 27 | Passed |
| FR-M2-07 Ordering | TC-M2-11, 12, 13, 28 | Passed |
| FR-M2-08 Monitor isolation | TC-M2-14, 15 | Passed |
| FR-M2-09 Determinism | TC-M2-22 | Passed |
| FR-M2-10 M01 integration | TC-M2-23 and integration test | Passed |

## Nonfunctional Requirements

| Requirement | Verification | Status |
|---|---|---|
| NFR-M2-01 Offline testability | Local pytest execution | Passed |
| NFR-M2-02 Code quality | Ruff lint and format | Passed |
| NFR-M2-03 Idempotent decisions | TC-M2-10, 27 and timeline | Passed for local scope |
| NFR-M2-04 Data validation | TC-M2-16 through 21 | Passed for tested inputs |
| NFR-M2-05 Security and cost | No AWS dependency in M02 engine | Local design verified |
| NFR-M2-06 Reproducibility | uv and recorded environment | Verified in current environment |

## Actual Execution

- 28 planned test scenario groups mapped.
- 56 M02 automated executions passed.
- 81 full regression executions passed.
- Ruff lint and formatting passed.
- Local incident demonstration verified OPEN and RESOLVED.

## Evidence

- [M02 Test Report](../milestones/M02/TEST_REPORT.md)
- [M02 Implementation](../milestones/M02/IMPLEMENTATION.md)
- [M02 pytest evidence](../milestones/M02/evidence/pytest-m02.txt)
- [Regression evidence](../milestones/M02/evidence/pytest-regression.txt)
- [Timeline evidence](../milestones/M02/evidence/incident-timeline.json)

## Limitations

This RTM establishes local verification only.

It does not claim distributed exactly-once delivery,
cloud persistence, production security certification,
or full historical event deduplication.

---

## M03 — Planned Requirements Traceability

**Status:** Offline implementation verified; cloud tests pending.

| Requirement | Planned tests |
|---|---|
| FR-M3-01 Infrastructure as Code | TC-M3-01, 02 |
| FR-M3-02 Event bus | TC-M3-03 |
| FR-M3-03 Processing queue | TC-M3-04 |
| FR-M3-04 Dead-letter queue | TC-M3-05, 06 |
| FR-M3-05 State table | TC-M3-08 |
| FR-M3-06 Security | TC-M3-07, 12, 15 |
| FR-M3-07 Parameters and outputs | TC-M3-09, 10, 14 |
| FR-M3-08 Teardown | TC-M3-13, 19, 20 |
| FR-M3-09 Resource scope | TC-M3-02, 11 |
| NFR-M3-01 Deployment gate | TC-M3-17 |
| NFR-M3-02 Offline testing | TC-M3-01 to 16 |
| NFR-M3-03 Cost | TC-M3-17, 20 |
| NFR-M3-04 Credentials | TC-M3-15 |
| NFR-M3-05 Cleanup | TC-M3-13, 19, 20 |
| NFR-M3-06 Regression | TC-M3-16 |
| NFR-M3-07 Evidence | TC-M3-18 to 20 |

Mappings above are planned, not verified results.

See [M03 Test Plan](../milestones/M03/TEST_PLAN.md).

### M03 Actual Offline Verification

| Test scope | Result |
|---|---|
| TC-M3-01 through TC-M3-15 | PASS |
| TC-M3-16 regression and static checks | PASS |
| TC-M3-17 through TC-M3-20 | NOT EXECUTED |

- [Implementation](../milestones/M03/IMPLEMENTATION.md)
- [Test Report](../milestones/M03/TEST_REPORT.md)
- [M03 pytest evidence](../milestones/M03/evidence/pytest-m03.txt)
- [CloudFormation lint evidence](../milestones/M03/evidence/cfn-lint.txt)

No live AWS verification or full M03 acceptance is claimed.
