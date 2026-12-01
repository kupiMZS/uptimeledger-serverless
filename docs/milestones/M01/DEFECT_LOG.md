# M01 — Defect and Quality-Issue Log

## QI-M01-001 — Python Import Ordering

Category: Code quality

Severity: Low

Detection: Ruff I001 check

Affected file: scripts/capture-m1-demo.py

Description:
The imports were not organized according to Ruff rules.

Root cause:
The initial import order did not match the configured
linting convention.

Corrective action:
Run `uv run ruff check . --fix` to sort imports.

Verification:
Passed after final Ruff verification.

## QI-M01-002 — Earlier datetime.UTC warning

Category: Code quality

Severity: Low

Detection: Ruff UP017 check

Affected file: src/uptimeledger/checker.py

Description:
The checker initially used timezone.utc rather than
the preferred datetime.UTC alias.

Corrective action:
Ruff automatically updated the code.

Verification:
Subsequent Ruff and pytest checks passed.

## Open Defects

No functional test failures were observed in the
25-test execution reported on December 1, 2026.

This does not prove the software is defect-free.
