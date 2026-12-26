# M04 — Implementation Notes

## 1. Application modules

### `src/uptimeledger/processor.py`

- `parse_observation`: decodes an SQS message body containing an EventBridge envelope and validates the observation.
- `process_observation`: loads current state, applies the M02 transition, and persists an applicable result through compare-and-set.
- `process_batch`: validates SQS records, processes each message, and returns `batchItemFailures`.
- `StateStore`: protocol defining the persistence boundary.
- `ConcurrentUpdateError` and `StateStoreError`: explicit persistence/concurrency failure types.

The processor does not call AWS SDK methods directly. It depends on the `StateStore` protocol, allowing isolated unit tests.

### `src/uptimeledger/dynamodb_store.py`

- Serializes `IncidentState` fields to DynamoDB attribute values.
- Deserializes and validates persisted state.
- Uses consistent reads.
- Uses conditional `PutItem` operations for initial creation and sequence-checked updates.
- Converts AWS client failures and invalid stored data into `StateStoreError`.
- Returns a conflict result for `ConditionalCheckFailedException`.

### `src/uptimeledger/lambda_handler.py`

- `get_store` reads `STATE_TABLE_NAME`.
- The DynamoDB client/store is cached with `lru_cache(maxsize=1)` for reuse within a warm execution environment.
- `lambda_handler` passes the SQS event and store to `process_batch`.

## 2. CloudFormation

`infrastructure/cloudformation/m04-pipeline.yaml` defines the EventBridge bus and rule, processing queue, two DLQs, queue policy, DynamoDB table, Lambda function, runtime role, log group, and event source mapping.

The template requires:
- `Environment`
- `LambdaCodeBucket`
- `LambdaCodeKey`

The artifact bucket and uploaded ZIP are deployment prerequisites, not resources created by this template.

## 3. Lambda configuration

- Runtime: `python3.15`
- Architecture: `x86_64`
- Memory: 256 MB
- Timeout: 30 seconds
- Reserved concurrency: 2
- Environment variable: `STATE_TABLE_NAME`
- Handler: `uptimeledger.lambda_handler.lambda_handler`

The SQS event source mapping uses batch size 5, maximum concurrency 2, and `ReportBatchItemFailures`.

## 4. Packaging

`scripts/build_m04_lambda.sh` performs the deployment packaging process:

1. Checks dependency lock consistency.
2. Exports production dependencies without development dependencies.
3. Installs hash-verified binary wheels for the target Linux platform.
4. Copies the application package into the deployment directory.
5. Runs isolated import checks for the handler and runtime dependencies.
6. Creates the Lambda ZIP archive.
7. Checks required archive members and ZIP integrity.

### Verified packaging results

The final offline packaging verification completed successfully using Python 3.15.3.

| Property | Verified result |
|---|---|
| Archive entries | 2,475 |
| Compressed size | 18,758,329 bytes |
| Uncompressed size | 26,384,574 bytes |
| ZIP integrity | Passed |
| Packaging import check | Passed |
| Independent isolated imports | 6 passed |
| SHA-256 verification | Passed |

SHA-256:

`ad9f3798c420058727c4b77e5f60fc7aef5a245a8242e54af84a2baf4158a2fb`

The isolated import verification confirmed that the following modules load directly from the generated ZIP:

- `boto3`
- `httpx`
- `urllib3`
- `uptimeledger.processor`
- `uptimeledger.dynamodb_store`
- `uptimeledger.lambda_handler`

### Packaging evidence

- `evidence/LAMBDA_PACKAGING_VERIFICATION.log`
- `evidence/ISOLATED_IMPORT_VERIFICATION.log`
- `evidence/FINAL_OFFLINE_VERIFICATION.log`

The deployment artifact was generated in a temporary local directory and was not uploaded to AWS.

For deployment, the artifact should be uploaded under a content-addressed S3 key. The SHA-256 checksum must be verified and recorded in the deployment evidence.

These results establish offline packaging verification only, not successful AWS Lambda deployment or live execution.

## 5. Implementation boundaries

- No scheduled check invocation is implemented here.
- No event publisher is included in this stack.
- No SNS notification integration is implemented.
- No reporting/S3 archive is implemented.
- No live AWS execution is claimed by local implementation or packaging checks.
