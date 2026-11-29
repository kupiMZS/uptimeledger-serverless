#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

EVIDENCE="docs/milestones/M01/evidence"
mkdir -p "$EVIDENCE"

echo "=== Environment Information ==="

{
  date -u
  lsb_release -a
  uv --version
  uv run python --version
  uv run pytest --version
  uv run ruff --version
  git rev-parse --short HEAD
} > "$EVIDENCE/environment.txt" 2>&1

echo "=== Running pytest ==="

uv run pytest -v 2>&1 | tee "$EVIDENCE/pytest-results.txt"

echo "=== Running Ruff lint ==="

uv run ruff check . 2>&1 | tee "$EVIDENCE/ruff-lint.txt"

echo "=== Running Ruff formatting check ==="

uv run ruff format --check . 2>&1 | tee "$EVIDENCE/ruff-format.txt"

echo "=== SQA Evidence Collection Completed ==="
