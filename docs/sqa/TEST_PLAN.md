# UptimeLedger — Software Quality Assurance Test Plan

## 1. Purpose

Verify that UptimeLedger satisfies its functional and
nonfunctional requirements.

## 2. Milestone 1 Testing Strategy

The project will use:

- pytest for automated testing
- HTTPX MockTransport for simulated HTTP responses
- Ruff for linting
- Ruff for formatting verification
- A local HTTP server for integration demonstrations

## 3. Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| TC-M1-01 | HTTP 200 | Healthy |
| TC-M1-02 | HTTP 204 | Healthy |
| TC-M1-03 | HTTP 301, 404 or 503 | Unhealthy |
| TC-M1-04 | Request timeout | Timeout recorded |
| TC-M1-05 | Connection failure | Network error recorded |
| TC-M1-06 | Invalid or unauthorized URL | Input rejected |
| TC-M1-07 | Invalid monitor ID or timeout | Input rejected |
| TC-M1-08 | Structured result | Correct fields generated |
| TC-M1-09 | Real localhost HTTP responses | Status and classification correct |
| TC-M1-10 | Real localhost timeout | Timeout recorded, unhealthy result |
| TC-M1-11 | Real CLI subprocess | Exit code and JSON correct |
| TC-M1-12 | CLI unit tests | Healthy/unhealthy JSON and exits correct |
| TC-M1-13 | Invalid CLI URL | CLI exits with argument error 2 |
| TC-M1-14 | Package import | Import succeeds |

## 4. Verification Commands

Run:

    uv run pytest -v
    uv run ruff check .
    uv run ruff format --check .

## 5. Quality Gates

Milestone 1 can pass only when:

- All planned unit tests pass
- No linting errors remain
- Formatting validation passes
- Local demonstrations work
- Requirements are traceable to tests
- Documentation is completed

## 6. Defect Management

Any discovered defect must be documented with:

- Defect identifier
- Description
- Root cause
- Corrective action
- Retest result

## 7. Test Evidence

Actual results will be stored in:

docs/milestones/M01/evidence/

Test reports must contain observed outputs,
not copied expected results.


## 8. M01 Test Planning Supplement (Retrospective)

TC-M1-09 through TC-M1-14 were documented after the original plan to
reflect the integration, CLI, and import checks actually implemented.
They must not be described as having been approved before execution.

The exact observed 25 pytest case IDs, their grouped test-case mapping,
expected outcomes, and execution results are recorded in the
[M01 Test Report](../milestones/M01/TEST_REPORT.md).

This project-wide plan is the testing-policy source of truth. The
milestone report is the source of truth for actual test observations.
