# M02 — Defect and Corrective Action Log

**Milestone:** Incident Intelligence
**Review status:** Prepared for pull-request review
**Scope:** Application testing and documentation quality

## 1. Evidence Policy

A passing test suite does not prove software is defect-free.

This log separates observed documentation process problems
from application defects and future engineering risks.

## 2. Recorded Findings

| ID | Category | Finding | Resolution | Status |
|---|---|---|---|---|
| DOC-M2-01 | Documentation tooling | Initial test-report parser failed on parameterized pytest IDs containing spaces | Used line-based parsing and verified 56 executions and 28 groups | Resolved |
| DOC-M2-02 | Formatting | Ruff rejected a Python snippet in IMPLEMENTATION.md | Applied Ruff formatter and reran verification | Resolved |
| DOC-M2-03 | Shell workflow | Incorrect heredoc command interrupted LEARNING_GUIDE.md generation and created accidental root files | Rebuilt guide and removed 13 accidental files | Resolved |

## 3. Finding DOC-M2-01

### Observed behavior

The first reporting command stopped with:

    Expected 56 distinct passing M02 tests

### Root cause

Its regular expression used a non-whitespace match
that could not capture pytest parameter IDs containing
spaces, such as a timestamp validation case.

### Corrective action

The parser now extracts each full node ID by splitting
the line at the pytest PASSED marker.

### Verification

The corrected report generator identified:

- 56 passing M02 executions
- 55 unit executions
- 1 integration execution
- 28 planned scenario groups
- 4 supplemental test executions

The output was saved in TEST_REPORT.md.

## 4. Finding DOC-M2-02

Ruff identified a reformattable Python snippet
inside IMPLEMENTATION.md.

The snippet was reformatted.

The subsequent verification reported:

    42 files already formatted

All 81 regression tests also passed.

## 5. Finding DOC-M2-03

An incorrectly formed shell heredoc caused Markdown
content to be interpreted as Bash commands.

Thirteen accidental untracked files were identified
and removed using an explicit filename allowlist.

The learning guide was recreated and validated
before the planning baseline was committed.

## 6. Application Defect Assessment

No failing M02 application tests appear in the
saved final pytest execution evidence.

This is not equivalent to a formal claim that
all possible defects have been eliminated.

## 7. Future Engineering Risks

- Durable state persistence is not implemented.
- Distributed concurrent processing is not verified.
- Full historical event deduplication is not provided.
- Duplicate payload equality is not verified.
- Production event ordering is not yet designed.
- Exactly-once external notification delivery is not guaranteed.

These limitations belong to future integration
design and are not recorded as resolved defects.

## 8. Closure

Observed documentation findings have corrective actions.

Local M02 functional verification passed.

Final milestone review and pull-request merge remain pending.
