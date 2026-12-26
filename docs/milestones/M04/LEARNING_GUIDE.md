# M04 — Learning Guide

## 1. Why asynchronous processing?

A monitoring check should not need to wait for all incident-state persistence work to finish. EventBridge and SQS decouple event publication from processing, absorb bursts, and allow the consumer to retry failures.

## 2. EventBridge versus SQS

- EventBridge matches events against an event pattern and routes matching events to targets.
- SQS stores messages until a consumer processes and acknowledges them.
- EventBridge is the routing layer; SQS is the durable buffer in this design.

## 3. Why a Lambda event source mapping?

The mapping lets Lambda poll SQS and invoke the processor with batches. `ReportBatchItemFailures` allows the function to identify failed records without forcing successful records in the same batch to be retried.

## 4. Why two dead-letter queues?

The failures occur at different stages:
- Routing DLQ: EventBridge cannot deliver an event to the SQS target.
- Processing DLQ: a message reaches SQS but repeatedly fails during consumer processing.

Separating them makes diagnosis more precise.

## 5. Why conditional DynamoDB writes?

Two workers can read the same old state. If both write without a condition, the later write can overwrite a newer transition. Comparing the expected sequence during `PutItem` prevents that lost-update scenario.

## 6. Why reuse the M02 state machine?

M02 contains the incident rules. M04 adds asynchronous delivery and durable persistence without duplicating the business rules in a second implementation.

## 7. Important operational lesson

A successful local unit test does not prove that EventBridge, SQS, Lambda, IAM, and DynamoDB work together in AWS. Live integration evidence requires an authorized deployment and a controlled event test.

## 8. Suggested study topics

- EventBridge event patterns and target retry policies.
- SQS visibility timeout, redrive policy, and DLQs.
- Lambda SQS event source mappings and partial batch responses.
- DynamoDB conditional expressions and optimistic concurrency.
- IAM resource-level permissions.
- CloudFormation dependency ordering and deletion policies.
- Reproducible Python packaging for Lambda.
