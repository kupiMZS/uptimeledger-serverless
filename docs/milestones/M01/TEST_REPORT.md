# M01 — Test Execution & STLC Closure Report

> **Milestone:** Python HTTP Monitoring Engine  
> **Execution evidence date:** December 1, 2026  
> **Test status:** 25/25 recorded pytest cases passed  
> **Scope:** Local loopback demonstration only — no AWS deployment

## 1. Purpose

This report records **observed outcomes** for the tests implemented for
M01 and maps them to the scenario IDs from the SQA test plan. The tests
were run previously; this report has been assembled retrospectively from
the checked-in evidence rather than presenting another invented run.

## 2. Testing lifecycle

```mermaid
flowchart LR
    A[Review M01 requirements] --> B[Prepare test plan]
    B --> C[Implement unit tests]
    C --> D[Run localhost integration tests]
    D --> E[Record results and defects]
    E --> F[Retest and capture evidence]
    F --> G[Technical test closure]
```

The original plan contained TC-M1-01 through TC-M1-08. TC-M1-09 to 14
were added as an honest retrospective mapping of tests already executed.

## 3. Environment and methods

- **Runtime:** Ubuntu 26.04.1 LTS, Python 3.15.2
- **Framework:** pytest 9.2.0; HTTPX MockTransport for unit tests
- **Integration:** Real `ThreadingHTTPServer` bound to `127.0.0.1`
- **CLI:** Subprocess invocation of `uptimeledger.cli`
- **Quality tools:** Ruff lint and formatter
- **Environment evidence:** [environment.txt](evidence/environment.txt)
- **Raw test output:** [pytest-results.txt](evidence/pytest-results.txt)

**Observed test counts:** 18 unit/smoke,
7 integration; **25 total**.
All 25 recorded cases have `PASSED` results. The exact evidence entries
are listed below.

## 4. Test case execution matrix

| Test group | Actual pytest case ID | Expected behavior | Observed | Level |
|---|---|---|---|---|
| `TC-M1-09` | `tests/integration/test_local_http.py::test_real_http_responses[/healthy-200-healthy]` | Correct HTTP status and health | **PASS** | Integration |
| `TC-M1-09` | `tests/integration/test_local_http.py::test_real_http_responses[/unhealthy-503-unhealthy]` | Correct HTTP status and health | **PASS** | Integration |
| `TC-M1-09` | `tests/integration/test_local_http.py::test_real_http_responses[/redirect-302-unhealthy]` | Correct HTTP status and health | **PASS** | Integration |
| `TC-M1-09` | `tests/integration/test_local_http.py::test_real_http_responses[/missing-404-unhealthy]` | Correct HTTP status and health | **PASS** | Integration |
| `TC-M1-10` | `tests/integration/test_local_http.py::test_real_http_timeout` | Timeout returned as unhealthy | **PASS** | Integration |
| `TC-M1-11` | `tests/integration/test_local_http.py::test_real_cli_execution[/healthy-0]` | Exit 0/1 and structured JSON | **PASS** | Integration |
| `TC-M1-11` | `tests/integration/test_local_http.py::test_real_cli_execution[/unhealthy-1]` | Exit 0/1 and structured JSON | **PASS** | Integration |
| `TC-M1-01` | `tests/unit/test_checker.py::test_http_200_is_healthy` | 2xx response is healthy | **PASS** | Unit / smoke |
| `TC-M1-02` | `tests/unit/test_checker.py::test_http_204_is_healthy` | 2xx no-content response is healthy | **PASS** | Unit / smoke |
| `TC-M1-03` | `tests/unit/test_checker.py::test_non_success_responses[301]` | Non-2xx response is unhealthy | **PASS** | Unit / smoke |
| `TC-M1-03` | `tests/unit/test_checker.py::test_non_success_responses[404]` | Non-2xx response is unhealthy | **PASS** | Unit / smoke |
| `TC-M1-03` | `tests/unit/test_checker.py::test_non_success_responses[503]` | Non-2xx response is unhealthy | **PASS** | Unit / smoke |
| `TC-M1-04` | `tests/unit/test_checker.py::test_timeout` | Unhealthy with timeout error | **PASS** | Unit / smoke |
| `TC-M1-05` | `tests/unit/test_checker.py::test_connection_failure` | Unhealthy with network_error | **PASS** | Unit / smoke |
| `TC-M1-06` | `tests/unit/test_checker.py::test_invalid_urls_are_rejected[http://example.com]` | ValueError raised | **PASS** | Unit / smoke |
| `TC-M1-06` | `tests/unit/test_checker.py::test_invalid_urls_are_rejected[https://127.0.0.1]` | ValueError raised | **PASS** | Unit / smoke |
| `TC-M1-06` | `tests/unit/test_checker.py::test_invalid_urls_are_rejected[file:///tmp/test]` | ValueError raised | **PASS** | Unit / smoke |
| `TC-M1-06` | `tests/unit/test_checker.py::test_invalid_urls_are_rejected[http://127.0.0.1:99999]` | ValueError raised | **PASS** | Unit / smoke |
| `TC-M1-06` | `tests/unit/test_checker.py::test_invalid_urls_are_rejected[http://127.0.0.1.evil.test]` | ValueError raised | **PASS** | Unit / smoke |
| `TC-M1-07` | `tests/unit/test_checker.py::test_invalid_configuration` | Empty monitor ID/zero timeout rejected | **PASS** | Unit / smoke |
| `TC-M1-08` | `tests/unit/test_checker.py::test_structured_result` | Expected fields, UTC timestamp, latency | **PASS** | Unit / smoke |
| `TC-M1-12` | `tests/unit/test_cli.py::test_cli_healthy` | JSON and process status correct | **PASS** | Unit / smoke |
| `TC-M1-12` | `tests/unit/test_cli.py::test_cli_unhealthy` | JSON and process status correct | **PASS** | Unit / smoke |
| `TC-M1-13` | `tests/unit/test_cli.py::test_cli_rejects_invalid_url` | CLI parsing error exits 2 | **PASS** | Unit / smoke |
| `TC-M1-14` | `tests/unit/test_package.py::test_package_import` | Python package imports | **PASS** | Unit / smoke |

These are **25 individual pytest executions** representing **14 grouped
test scenarios**; parameterized runs are displayed individually.

## 5. Local CLI demonstration results

| Scenario | Observed classification | HTTP | Error type | Exit | Measured latency |
|---|---|---|---|---|---|
| healthy | healthy | 200 | none | 0 | 41.95 ms |
| unhealthy | unhealthy | 503 | none | 1 | 25.91 ms |
| redirect | unhealthy | 302 | none | 1 | 28.93 ms |
| timeout | unhealthy | — | timeout | 1 | 76.21 ms |

Source: [local-demo-results.json](evidence/local-demo-results.json).
Latencies are individual wall-clock measurements, **not** performance
benchmarks or steady-state averages. A timeout may exceed its configured
value because the full HTTP operation includes other overhead.

## 6. Static analysis and formatting

- **Lint:** All checks passed!
- **Formatting:** 25 files already formatted
- **Defect evidence:** [DEFECT_LOG.md](DEFECT_LOG.md) records import-order
  and `datetime.UTC` corrective work.

## 7. Requirements verification

The [requirements traceability matrix](../../requirements/RTM.md)
connects `FR-M1-01` through `FR-M1-06` to the test groups above.

The result supports M01's specified local functionality. It does **not**
establish full code coverage, production security, cloud cost assurance,
or successful live AWS service operation.

## 8. Exit criteria and limitations

| Closure criterion | Evidence | Outcome |
|---|---|---|
| Unit and integration behaviors | 25 stored pytest PASS records | Met |
| Controlled live demo | Four verified JSON scenario records | Met |
| Code style and static lint | Ruff artifacts | Met |
| Defects corrected | Issue log and final passing checks | Met for recorded issues |
| Traceability | RTM links to implemented tests | Met for defined M01 scope |
| GitHub CI | No workflow was configured in M01 | Deferred |
| Coverage percentage | No coverage tool report saved | Not measured |
| Full security assessment | Loopback-only learning-stage tests | Not performed |
| AWS account cost inventory | Not part of M01 execution | Not performed |

## 9. STLC closure decision

**Technical test closure: PASS for the defined local M01 acceptance
criteria**, based on the recorded December 1, 2026 test evidence.

This report is a retrospective improvement to documentation; it does
not imply the tests were rerun when the report was generated. A fresh
local regression run is required as part of this documentation PR.
