# 🧪 M02 — Software Testing Life Cycle Plan

> **Status:** Executed locally — see TEST_REPORT.md
>
> **Testing framework:** pytest
>
> **Environment:** Local Python, no AWS

## 1. Purpose

Verify the incident intelligence engine against
M02 functional and nonfunctional requirements.

The objective is not merely to make tests pass.

Testing must demonstrate correct behavior under
normal, boundary and exceptional conditions.

## 2. Test Strategy

~~~mermaid
flowchart TD
    A["Analyze Requirements"] --> B["Design Test Cases"]
    B --> C["Prepare Test Fixtures"]
    C --> D["Write Automated Tests"]
    D --> E["Execute Tests"]
    E --> F["Record Actual Results"]
    F --> G["Defect Tracking"]
    G --> H["Retesting"]
    H --> I["STLC Closure"]
~~~

## 3. Testing Levels

### Unit testing

Verify state transitions, counters, event validation,
ordering rules and incident signal generation.

### Integration testing

Verify that an M01 CheckResult can be converted into
an M02 observation and processed correctly.

### Regression testing

Verify that the original M01 functionality continues
working after M02 is introduced.

### Negative testing

Verify malformed input, conflicting event identities,
sequence gaps and mismatched monitors.

## 4. Planned Functional Test Cases

| Test ID | Scenario | Expected result | Requirement |
|---|---|---|---|
| TC-M2-01 | Healthy observation in UP | Remain UP | FR-M2-02 |
| TC-M2-02 | First consecutive failure | Transition to SUSPECT | FR-M2-03 |
| TC-M2-03 | Second consecutive failure | Remain SUSPECT | FR-M2-03 |
| TC-M2-04 | Third consecutive failure | DOWN and one OPEN | FR-M2-03 |
| TC-M2-05 | Success during SUSPECT | Return UP | FR-M2-04 |
| TC-M2-06 | Additional failure in DOWN | Remain DOWN, no OPEN | FR-M2-03 |
| TC-M2-07 | First success during DOWN | RECOVERING | FR-M2-04 |
| TC-M2-08 | Second consecutive success | UP and one RESOLVED | FR-M2-04 |
| TC-M2-09 | Failure during RECOVERING | DOWN, same incident | FR-M2-05 |
| TC-M2-10 | Retry latest identical event | Unchanged, no signal | FR-M2-06 |
| TC-M2-11 | Same sequence, different ID | Conflict rejected | FR-M2-07 |
| TC-M2-12 | Lower sequence | Stale, unchanged | FR-M2-07 |
| TC-M2-13 | Missing sequence | Gap error | FR-M2-07 |
| TC-M2-14 | Observation from wrong monitor | Rejected | FR-M2-08 |
| TC-M2-15 | Independent monitor states | No cross-monitor changes | FR-M2-08 |
| TC-M2-16 | Empty monitor or event ID | Rejected | FR-M2-01 |
| TC-M2-17 | Invalid sequence number | Rejected | FR-M2-01 |
| TC-M2-18 | Invalid or non-UTC timestamp | Rejected | FR-M2-01 |
| TC-M2-19 | Invalid health classification | Rejected | FR-M2-01 |
| TC-M2-20 | Contradictory HTTP/error fields | Rejected | FR-M2-01 |
| TC-M2-21 | Invalid HTTP code or latency | Rejected | FR-M2-01 |
| TC-M2-22 | Repeated same state and event inputs | Deterministic output | FR-M2-09 |
| TC-M2-23 | M01 result conversion | Valid structured observation | FR-M2-10 |
| TC-M2-24 | Complete outage and recovery timeline | One OPEN, one RESOLVED | FR-M2-03, 04 |
| TC-M2-25 | Interrupted recovery timeline | No second OPEN | FR-M2-05 |
| TC-M2-26 | Stable incident identifier | Same ID until resolution | FR-M2-05 |
| TC-M2-27 | Duplicate after incident opening | No extra OPEN | FR-M2-06 |
| TC-M2-28 | Fresh monitor expects sequence 1 | Reject sequence gap | FR-M2-07 |

These are **28 planned test scenarios**, not
28 tests that have already passed.

Parameterized tests may produce additional executions.

## 5. Expected Behavior Examples

### Example A — Confirm an outage

Input sequence:

    unhealthy -> unhealthy -> unhealthy

Expected states:

    UP -> SUSPECT -> SUSPECT -> DOWN

Expected signals:

    none -> none -> OPEN

### Example B — Confirm recovery

Starting from DOWN:

    healthy -> healthy

Expected states:

    DOWN -> RECOVERING -> UP

Expected signals:

    none -> RESOLVED

### Example C — Interrupted recovery

Starting from DOWN:

    healthy -> unhealthy -> healthy -> healthy

Expected states:

    RECOVERING -> DOWN -> RECOVERING -> UP

Expected result:

    No duplicate OPEN signal.
    One RESOLVED signal.

## 6. Nonfunctional Test Strategy

| Quality concern | Verification |
|---|---|
| Determinism | Repeat identical transitions |
| Offline operation | Run tests without cloud access |
| Reproducibility | Use uv and locked dependencies |
| Code quality | Ruff lint and formatting |
| Input safety | Reject malformed event values |
| State isolation | Test independent monitors |
| Regression safety | Run full M01 + M02 suite |
| Idempotency | Retry duplicate observations |

## 7. Test Environment

Planned tools:

- Ubuntu Linux
- Python 3.15
- uv
- pytest
- Ruff
- HTTPX for M01 integration fixtures

No cloud credentials or external API are required.

## 8. Defect Management

Each discovered defect will have:

- Defect ID
- Description
- Severity
- Reproduction steps
- Expected behavior
- Actual behavior
- Root cause
- Corrective action
- Retest result
- Final status

Observed findings are recorded in [DEFECT_LOG.md](DEFECT_LOG.md).

## 9. Evidence Collection

Actual outputs will be collected under:

    docs/milestones/M02/evidence/

Planned evidence includes:

- Test execution output
- Ruff lint and formatting output
- Environment information
- Deterministic scenario demonstration
- Requirement-to-test verification results

Screenshots are optional when text-based terminal
evidence is more accurate and reproducible.

## 10. Exit Criteria

M02 testing can close only when:

- All required tests pass.
- No unresolved blocking defects remain.
- Regression tests pass.
- Duplicate and ordering scenarios are verified.
- Actual test outputs are saved.
- Requirements are traceable to tests.
- Known limitations are documented.
- Completion and security reviews are finished.

## 11. Current Execution Status

**EXECUTED — 56 M02 tests and 81 regression tests passed.**

Actual outcomes are recorded in [TEST_REPORT.md](TEST_REPORT.md).

The test report records the completed local execution,
while this plan preserves the original planned scenarios.
