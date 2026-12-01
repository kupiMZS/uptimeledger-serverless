# M02 — STLC Test Execution Report

> **Milestone:** Incident Intelligence
>
> **Status:** Local technical testing passed
>
> **Recorded M02 tests:** 56 passed
>
> **Full regression:** 81 passed
>
> **Source commit:** `d3dbf35`

## 1. Purpose

This report documents real execution evidence from M02.

It was generated from the committed pytest results and
incident-timeline JSON. It does not represent a new run.

## 2. STLC Process

~~~mermaid
flowchart LR
    A["Requirements"] --> B["Test Planning"]
    B --> C["Test Design"]
    C --> D["Execution"]
    D --> E["Evidence"]
    E --> F["Defect Review"]
    F --> G["Test Closure"]
~~~

## 3. Environment

The local verification uses Ubuntu, Python, uv,
pytest, HTTPX and Ruff.

See [environment evidence](evidence/environment.txt)
for recorded versions and the tested commit.

No AWS services were deployed.

## 4. Test Execution Summary

| Metric | Actual result |
|---|---|
| Planned scenario groups | 28 |
| M02 unit executions | 55 |
| M02 integration executions | 1 |
| Total M02 executions | 56 |
| M02 failures in final run | 0 |
| Additional test executions | 4 |
| Full regression suite | 81 passed |
| Ruff lint | Passed |
| Ruff formatting | Passed |

## 5. Individual Test Execution Matrix

| Group | Actual pytest node | Requirement | Expected | Result |
|---|---|---|---|---|
| TC-M2-01 | `tests/unit/test_incident.py::test_tc_m2_01_healthy_in_up` | FR-M2-02 | Remain UP | PASS |
| TC-M2-02 | `tests/unit/test_incident.py::test_tc_m2_02_first_failure` | FR-M2-03 | Transition to SUSPECT | PASS |
| TC-M2-03 | `tests/unit/test_incident.py::test_tc_m2_03_second_failure` | FR-M2-03 | Remain SUSPECT | PASS |
| TC-M2-04 | `tests/unit/test_incident.py::test_tc_m2_04_third_failure` | FR-M2-03 | DOWN and one OPEN | PASS |
| TC-M2-05 | `tests/unit/test_incident.py::test_tc_m2_05_success_in_suspect` | FR-M2-04 | Return UP | PASS |
| TC-M2-06 | `tests/unit/test_incident.py::test_tc_m2_06_failure_in_down` | FR-M2-03 | Remain DOWN, no OPEN | PASS |
| TC-M2-07 | `tests/unit/test_incident.py::test_tc_m2_07_first_recovery` | FR-M2-04 | RECOVERING | PASS |
| TC-M2-08 | `tests/unit/test_incident.py::test_tc_m2_08_second_recovery` | FR-M2-04 | UP and one RESOLVED | PASS |
| TC-M2-09 | `tests/unit/test_incident.py::test_tc_m2_09_recovery_interruption` | FR-M2-05 | DOWN, same incident | PASS |
| TC-M2-10 | `tests/unit/test_incident.py::test_tc_m2_10_immediate_duplicate` | FR-M2-06 | Unchanged, no signal | PASS |
| TC-M2-11 | `tests/unit/test_incident.py::test_tc_m2_11_conflicting_id` | FR-M2-07 | Conflict rejected | PASS |
| TC-M2-12 | `tests/unit/test_incident.py::test_tc_m2_12_stale_event` | FR-M2-07 | Stale, unchanged | PASS |
| TC-M2-13 | `tests/unit/test_incident.py::test_tc_m2_13_sequence_gap` | FR-M2-07 | Gap error | PASS |
| TC-M2-14 | `tests/unit/test_incident.py::test_tc_m2_14_wrong_monitor` | FR-M2-08 | Rejected | PASS |
| TC-M2-15 | `tests/unit/test_incident.py::test_tc_m2_15_monitor_isolation` | FR-M2-08 | No cross-monitor changes | PASS |
| TC-M2-16 | `tests/unit/test_incident.py::test_tc_m2_16_invalid_ids[changes0]` | FR-M2-01 | Rejected | PASS |
| TC-M2-16 | `tests/unit/test_incident.py::test_tc_m2_16_invalid_ids[changes1]` | FR-M2-01 | Rejected | PASS |
| TC-M2-16 | `tests/unit/test_incident.py::test_tc_m2_16_invalid_ids[changes2]` | FR-M2-01 | Rejected | PASS |
| TC-M2-16 | `tests/unit/test_incident.py::test_tc_m2_16_invalid_ids[changes3]` | FR-M2-01 | Rejected | PASS |
| TC-M2-17 | `tests/unit/test_incident.py::test_tc_m2_17_invalid_sequence[0]` | FR-M2-01 | Rejected | PASS |
| TC-M2-17 | `tests/unit/test_incident.py::test_tc_m2_17_invalid_sequence[-1]` | FR-M2-01 | Rejected | PASS |
| TC-M2-17 | `tests/unit/test_incident.py::test_tc_m2_17_invalid_sequence[1.5]` | FR-M2-01 | Rejected | PASS |
| TC-M2-17 | `tests/unit/test_incident.py::test_tc_m2_17_invalid_sequence[True]` | FR-M2-01 | Rejected | PASS |
| TC-M2-17 | `tests/unit/test_incident.py::test_tc_m2_17_invalid_sequence[1]` | FR-M2-01 | Rejected | PASS |
| TC-M2-18 | `tests/unit/test_incident.py::test_tc_m2_18_bad_timestamp[not a timestamp]` | FR-M2-01 | Rejected | PASS |
| TC-M2-18 | `tests/unit/test_incident.py::test_tc_m2_18_bad_timestamp[2026-12-01T12:00:00]` | FR-M2-01 | Rejected | PASS |
| TC-M2-18 | `tests/unit/test_incident.py::test_tc_m2_18_bad_timestamp[2026-12-01T12:00:00+06:00]` | FR-M2-01 | Rejected | PASS |
| TC-M2-19 | `tests/unit/test_incident.py::test_tc_m2_19_bad_classification[unknown]` | FR-M2-01 | Rejected | PASS |
| TC-M2-19 | `tests/unit/test_incident.py::test_tc_m2_19_bad_classification[UP]` | FR-M2-01 | Rejected | PASS |
| TC-M2-19 | `tests/unit/test_incident.py::test_tc_m2_19_bad_classification[HEALTHY]` | FR-M2-01 | Rejected | PASS |
| TC-M2-19 | `tests/unit/test_incident.py::test_tc_m2_19_bad_classification[None]` | FR-M2-01 | Rejected | PASS |
| TC-M2-20 | `tests/unit/test_incident.py::test_tc_m2_20_bad_http_error_combinations[changes0]` | FR-M2-01 | Rejected | PASS |
| TC-M2-20 | `tests/unit/test_incident.py::test_tc_m2_20_bad_http_error_combinations[changes1]` | FR-M2-01 | Rejected | PASS |
| TC-M2-20 | `tests/unit/test_incident.py::test_tc_m2_20_bad_http_error_combinations[changes2]` | FR-M2-01 | Rejected | PASS |
| TC-M2-20 | `tests/unit/test_incident.py::test_tc_m2_20_bad_http_error_combinations[changes3]` | FR-M2-01 | Rejected | PASS |
| TC-M2-20 | `tests/unit/test_incident.py::test_tc_m2_20_bad_http_error_combinations[changes4]` | FR-M2-01 | Rejected | PASS |
| TC-M2-20 | `tests/unit/test_incident.py::test_tc_m2_20_bad_http_error_combinations[changes5]` | FR-M2-01 | Rejected | PASS |
| TC-M2-21 | `tests/unit/test_incident.py::test_tc_m2_21_bad_numeric_fields[changes0]` | FR-M2-01 | Rejected | PASS |
| TC-M2-21 | `tests/unit/test_incident.py::test_tc_m2_21_bad_numeric_fields[changes1]` | FR-M2-01 | Rejected | PASS |
| TC-M2-21 | `tests/unit/test_incident.py::test_tc_m2_21_bad_numeric_fields[changes2]` | FR-M2-01 | Rejected | PASS |
| TC-M2-21 | `tests/unit/test_incident.py::test_tc_m2_21_bad_numeric_fields[changes3]` | FR-M2-01 | Rejected | PASS |
| TC-M2-21 | `tests/unit/test_incident.py::test_tc_m2_21_bad_numeric_fields[changes4]` | FR-M2-01 | Rejected | PASS |
| TC-M2-21 | `tests/unit/test_incident.py::test_tc_m2_21_bad_numeric_fields[changes5]` | FR-M2-01 | Rejected | PASS |
| TC-M2-21 | `tests/unit/test_incident.py::test_tc_m2_21_bad_numeric_fields[changes6]` | FR-M2-01 | Rejected | PASS |
| TC-M2-21 | `tests/unit/test_incident.py::test_tc_m2_21_bad_numeric_fields[changes7]` | FR-M2-01 | Rejected | PASS |
| TC-M2-22 | `tests/unit/test_incident.py::test_tc_m2_22_deterministic` | FR-M2-09 | Deterministic output | PASS |
| TC-M2-23 | `tests/unit/test_incident.py::test_tc_m2_23_m01_adapter` | FR-M2-10 | Valid structured observation | PASS |
| TC-M2-24 | `tests/unit/test_incident.py::test_tc_m2_24_full_timeline` | FR-M2-03, 04 | One OPEN, one RESOLVED | PASS |
| TC-M2-25 | `tests/unit/test_incident.py::test_tc_m2_25_interrupted_timeline` | FR-M2-05 | No second OPEN | PASS |
| TC-M2-26 | `tests/unit/test_incident.py::test_tc_m2_26_stable_incident_id` | FR-M2-05 | Same ID until resolution | PASS |
| TC-M2-27 | `tests/unit/test_incident.py::test_tc_m2_27_duplicate_down` | FR-M2-06 | No extra OPEN | PASS |
| TC-M2-28 | `tests/unit/test_incident.py::test_tc_m2_28_first_sequence_gap` | FR-M2-07 | Reject sequence gap | PASS |
| Additional | `tests/unit/test_incident.py::test_tc_m2_extra_error_observation` | Supplemental verification | See test assertion | PASS |
| Additional | `tests/unit/test_incident.py::test_tc_m2_extra_reused_event_id` | Supplemental verification | See test assertion | PASS |
| Additional | `tests/unit/test_incident.py::test_tc_m2_extra_invalid_state` | Supplemental verification | See test assertion | PASS |
| Additional | `tests/integration/test_incident_pipeline.py::test_m01_checkresult_flows_into_m02` | Supplemental verification | See test assertion | PASS |

The recorded pytest output supports these PASS results.

The individual assertions are defined in the test source.

See [M02 pytest evidence](evidence/pytest-m02.txt).

## 6. Observed Incident Timeline

| Sequence | Observation | New phase | Signal |
|---|---|---|---|
| 1 | unhealthy | SUSPECT | None |
| 2 | unhealthy | SUSPECT | None |
| 3 | unhealthy | DOWN | OPEN |
| 4 | healthy | RECOVERING | None |
| 5 | unhealthy | DOWN | None |
| 6 | healthy | RECOVERING | None |
| 7 | healthy | UP | RESOLVED |

The executed scenario opened one incident and resolved
the same incident after the recovery threshold was met.

The final state was UP.

## 7. Duplicate Event Verification

The executed duplicate retry produced:

- Disposition: duplicate
- State unchanged: true
- Additional signals: 0

See [timeline evidence](evidence/incident-timeline.json).

## 8. Code Quality Verification

The saved Ruff checks report successful linting
and formatting validation.

- [Ruff lint evidence](evidence/ruff-lint.txt)
- [Ruff formatting evidence](evidence/ruff-format.txt)

These checks apply to the source state recorded
when the evidence was captured.

## 9. Requirements Verification

All 28 planned test groups are represented by
passing pytest executions.

See the [RTM](../../requirements/RTM.md)
for requirement-level traceability.

## 10. Defect Assessment

No test failures appear in the final recorded
M02 execution.

This does not establish that the system is defect-free.

Documentation-generation or formatting issues are
reviewed separately from application defects.

## 11. Limitations

These tests do not establish:

- Production readiness
- Complete code or branch coverage
- Exactly-once distributed delivery
- Durable incident persistence
- Full historical event deduplication
- Live AWS integration or operational security

## 12. STLC Closure Decision

**PASS — Defined local technical test criteria.**

M02: 56 passing executions.

Full regression: 81 passing executions.

The local testing criteria passed, and the milestone
was merged through GitHub PR #6 as `7855e56`.
No GitHub automated checks were reported.
