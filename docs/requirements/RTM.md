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

## M02 — Planned Requirements Traceability

**Status:** Requirements and test planning in progress.

**Implementation:** Not started.

**Test execution:** Not started.

### Functional requirements

| Requirement | Planned test cases | Status |
|---|---|---|
| FR-M2-01 Observation contract | TC-M2-16 to 21 | Planned |
| FR-M2-02 Incident states | TC-M2-01 | Planned |
| FR-M2-03 Failure confirmation | TC-M2-02, 03, 04, 06, 24 | Planned |
| FR-M2-04 Recovery confirmation | TC-M2-05, 07, 08, 24 | Planned |
| FR-M2-05 Recovery interruption | TC-M2-09, 25, 26 | Planned |
| FR-M2-06 Duplicate protection | TC-M2-10, 27 | Planned |
| FR-M2-07 Event ordering | TC-M2-11, 12, 13, 28 | Planned |
| FR-M2-08 Monitor isolation | TC-M2-14, 15 | Planned |
| FR-M2-09 Deterministic engine | TC-M2-22 | Planned |
| FR-M2-10 M01 integration | TC-M2-23 | Planned |

### Nonfunctional requirements

| Requirement | Planned verification |
|---|---|
| NFR-M2-01 Offline testing | Local pytest execution |
| NFR-M2-02 Code quality | Ruff lint and format checks |
| NFR-M2-03 Idempotency | Duplicate and retry scenarios |
| NFR-M2-04 Data validation | Negative and boundary tests |
| NFR-M2-05 Security and cost | Local-only implementation review |
| NFR-M2-06 Reproducibility | uv environment and regression suite |

### Evidence policy

All M02 mappings above are planned.

Actual pytest test names, execution results, defects
and evidence will be recorded after implementation.

See the [M02 Test Plan](../milestones/M02/TEST_PLAN.md)
and [M02 Design](../milestones/M02/DESIGN.md).
