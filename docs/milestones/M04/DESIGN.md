# M04 — System Design

## 1. Design overview

M04 separates event delivery, buffering, processing, and state persistence:

- EventBridge matches the event contract.
- SQS buffers messages and decouples delivery from processing.
- Lambda consumes messages using an event source mapping.
- The processor applies the M02 incident state machine.
- DynamoDB stores the latest state for each monitor.

## 2. Event contract

The processor expects an EventBridge envelope with:

- `source`: `uptimeledger.monitoring`
- `detail-type`: `HealthObservation`
- `detail`: an object accepted by the application's `Observation` model.

The exact observation fields and validation rules remain defined in application code. This document intentionally does not invent a sample detail payload.

## 3. Processing sequence

```mermaid
sequenceDiagram
    participant EB as EventBridge
    participant SQS as Processing Queue
    participant L as Lambda
    participant P as Processor
    participant D as DynamoDB

    EB->>SQS: Deliver matching observation
    SQS->>L: Invoke with batch
    L->>P: process_batch(event, store)
    P->>D: Consistent read by monitor_id
    D-->>P: Current state or no item
    P->>P: Apply M02 transition
    P->>D: Conditional PutItem
    D-->>P: Write accepted or conditional conflict
    P-->>L: batchItemFailures
    L-->>SQS: Partial batch acknowledgement
```

## 4. State consistency

`StateStore` defines `load` and `compare_and_set`.

The processor reads the current state and records its last sequence. It computes the next state through the M02 transition function. If the transition is applicable, it writes only when the stored sequence still matches the expected predecessor.

For initial state creation, DynamoDB uses `attribute_not_exists(monitor_id)`. For subsequent updates, it compares the stored `last_sequence` to the expected sequence. A conditional conflict is reported rather than overwriting a newer state.

This is optimistic concurrency control. It does not claim globally ordered delivery from SQS or EventBridge.

## 5. Batch behavior

The processor validates the batch envelope and message identifiers before processing records. It then processes each record independently and returns failed message identifiers using the SQS partial-batch response format.

The Lambda event source mapping enables `ReportBatchItemFailures`. This prevents a single failed record from requiring every successfully processed record in the batch to be retried.

## 6. Failure paths

| Failure | Handling |
|---|---|
| EventBridge cannot deliver to processing queue | EventBridge target retry policy, then routing DLQ |
| Lambda processing fails for a record | Record ID returned in `batchItemFailures` |
| Message repeatedly fails | SQS redrive to processing DLQ after configured receive count |
| DynamoDB conditional write loses a race | Processor reports a concurrent update failure |
| Persisted state is malformed | Store raises `StateStoreError`; record is reported failed |
| Event envelope is invalid | Record is reported failed |

## 7. Infrastructure configuration

| Resource | Important configuration |
|---|---|
| EventBridge bus | Stack-derived custom bus |
| Processing queue | SQS-managed encryption; 4-day retention; 180-second visibility timeout |
| Processing DLQ | SQS-managed encryption; 14-day retention |
| Routing DLQ | SQS-managed encryption; 14-day retention |
| EventBridge rule | Matches the source and detail type; up to two retries; 300-second event age |
| DynamoDB | On-demand billing; `monitor_id` partition key; PITR disabled; deletion protection disabled |
| Lambda | Python 3.15; x86_64; 256 MB; 30-second timeout; reserved concurrency 2 |
| Event source mapping | Batch size 5; partial batch failures; maximum concurrency 2 |
| Log group | Seven-day retention |

## 8. Security boundaries

- EventBridge may send to the queues only through statements conditioned on the specific routing rule ARN.
- Lambda queue permissions are limited to the processing queue.
- DynamoDB permissions are limited to the monitor-state table.
- Log permissions are scoped to the processor log group.
- The Lambda role does not receive broad administrator permissions.
- The event producer's `events:PutEvents` permission is not created by this template and must be designed separately.

## 9. Design limitations

- No producer or scheduler is included.
- No notification target is included.
- No CloudWatch alarm is defined in this template.
- The table has no point-in-time recovery or deletion protection.
- Stack deletion removes stack-managed data and queues.
- The artifact bucket is external to this stack.
