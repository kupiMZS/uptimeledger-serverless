"""AWS Lambda entry point for UptimeLedger observations."""

import os
from functools import lru_cache

import boto3

from uptimeledger.dynamodb_store import DynamoDBStateStore
from uptimeledger.processor import process_batch


@lru_cache(maxsize=1)
def get_store() -> DynamoDBStateStore:
    """Initialize and reuse the DynamoDB client."""

    table_name = os.environ["STATE_TABLE_NAME"]

    return DynamoDBStateStore(
        boto3.client("dynamodb"),
        table_name,
    )


def lambda_handler(event: dict, _context: object) -> dict:
    """Consume an SQS event and return individual failures."""

    return process_batch(event, get_store())
