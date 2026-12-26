# M04 — Test Plan

## 1. Objectives

Verify event validation, incident-state processing, persistence consistency, batch failure reporting, infrastructure configuration, and reproducible Lambda packaging.

## 2. Unit tests — processor

- Valid EventBridge event parsing.
- Invalid JSON and malformed envelopes.
- Unsupported event source and detail type.
- Invalid observation fields and schema version.
- Initial state persistence.
- Duplicate and stale observation handling.
- Sequence gap and sequence conflict handling.
- Conditional write conflict.
- Incident opening and recovery transitions.
- Monitor isolation.
- Successful, partial-failure, and out-of-order batches.
- Concurrent update reporting.
- Invalid batch rejection before writes.

## 3. Unit tests — DynamoDB store

- Missing state and existing state reads.
- Initial conditional write.
- Conditional update of existing state.
- Conflicting initial creation and update.
- Invalid next sequence.
- Read and write access failures.
- Corrupted persisted fields.
- Lambda handler integration with a stubbed DynamoDB client.
- Database failure reporting.

## 4. Infrastructure tests

Verify:
- Exact resource inventory.
- Disposable deletion/update-replacement policies.
- EventBridge event pattern and target.
- SQS encryption and redrive settings.
- Queue visibility timeout.
- EventBridge queue policy source-ARN restrictions.
- Lambda runtime, handler, memory, timeout, and concurrency.
- Partial batch response configuration.
- Runtime role trust and permissions.
- Log retention.
- DynamoDB billing and protection settings.

## 5. Build and quality checks

Run from the repository root:

```bash
uv sync --locked --dev
uv lock --check
uv run --locked pytest -q
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked cfn-lint -t infrastructure/cloudformation/m03-core.yaml -r ap-south-1
uv run --locked cfn-lint -t infrastructure/cloudformation/m04-pipeline.yaml -r ap-south-1
scripts/build_m04_lambda.sh /tmp/uptimeledger-m04-artifacts
```

Inspect the ZIP checksum and archive contents after the build.

## 6. Test environment

- Local Python environment managed by uv.
- Locked project dependencies.
- Stubbed/mocked AWS clients for unit tests.
- No live AWS resources are required for the offline test suite.
- Do not use production credentials in unit tests.

## 7. Evidence

Capture genuine terminal output for:
- Full pytest summary.
- Ruff lint and formatting.
- Dependency lock verification.
- Both CloudFormation lint commands.
- Lambda build completion.
- ZIP integrity and SHA-256.

Live AWS evidence must be added only after a separate deployment authorization and actual execution.
