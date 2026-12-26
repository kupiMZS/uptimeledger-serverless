"""Offline DynamoDB adapter and Lambda entry-point tests."""

import json
from dataclasses import asdict, replace

import boto3
import pytest
from botocore.stub import Stubber

from uptimeledger import lambda_handler as handler
from uptimeledger.dynamodb_store import DynamoDBStateStore
from uptimeledger.incident import (
    IncidentState,
    Observation,
    Phase,
)
from uptimeledger.processor import (
    DETAIL_TYPE,
    EVENT_SOURCE,
    StateStoreError,
)

TABLE = "uptimeledger-test-monitor-state"

STATE = IncidentState(
    monitor_id="demo-api",
    phase=Phase.SUSPECT,
    failure_streak=1,
    last_sequence=1,
    last_event_id="event-1",
)

ITEM = {
    "monitor_id": {"S": "demo-api"},
    "phase": {"S": "SUSPECT"},
    "failure_streak": {"N": "1"},
    "success_streak": {"N": "0"},
    "last_sequence": {"N": "1"},
    "last_event_id": {"S": "event-1"},
    "active_incident_id": {"NULL": True},
}

READ_PARAMS = {
    "TableName": TABLE,
    "Key": {
        "monitor_id": {"S": "demo-api"},
    },
    "ConsistentRead": True,
}

CREATE_PARAMS = {
    "TableName": TABLE,
    "Item": ITEM,
    "ConditionExpression": "attribute_not_exists(#pk)",
    "ExpressionAttributeNames": {
        "#pk": "monitor_id",
    },
}

UPDATE_PARAMS = {
    "TableName": TABLE,
    "Item": {
        **ITEM,
        "failure_streak": {"N": "2"},
        "last_sequence": {"N": "2"},
        "last_event_id": {"S": "event-2"},
    },
    "ConditionExpression": "#seq = :expected",
    "ExpressionAttributeNames": {
        "#seq": "last_sequence",
    },
    "ExpressionAttributeValues": {
        ":expected": {"N": "1"},
    },
}


@pytest.fixture
def stubbed_store():
    client = boto3.client(
        "dynamodb",
        region_name="ap-south-1",
        aws_access_key_id="testing",
        aws_secret_access_key="testing",
        aws_session_token="testing",
    )

    with Stubber(client) as stubber:
        yield DynamoDBStateStore(client, TABLE), stubber

        stubber.assert_no_pending_responses()

    client.close()


def test_missing_state(stubbed_store):
    store, stubber = stubbed_store

    stubber.add_response("get_item", {}, READ_PARAMS)

    assert store.load("demo-api") is None


def test_load_existing_state(stubbed_store):
    store, stubber = stubbed_store

    stubber.add_response("get_item", {"Item": ITEM}, READ_PARAMS)

    assert store.load("demo-api") == STATE


def test_initial_conditional_write(stubbed_store):
    store, stubber = stubbed_store

    stubber.add_response("put_item", {}, CREATE_PARAMS)

    assert store.compare_and_set(STATE, expected_sequence=None)


def test_existing_conditional_write(stubbed_store):
    store, stubber = stubbed_store

    updated = replace(
        STATE,
        failure_streak=2,
        last_sequence=2,
        last_event_id="event-2",
    )

    stubber.add_response("put_item", {}, UPDATE_PARAMS)

    assert store.compare_and_set(updated, expected_sequence=1)


def test_conflicting_creation(stubbed_store):
    store, stubber = stubbed_store

    stubber.add_client_error(
        "put_item",
        service_error_code="ConditionalCheckFailedException",
        expected_params=CREATE_PARAMS,
    )

    assert not store.compare_and_set(STATE, expected_sequence=None)


def test_conflicting_update(stubbed_store):
    store, stubber = stubbed_store

    updated = replace(
        STATE,
        failure_streak=2,
        last_sequence=2,
        last_event_id="event-2",
    )

    stubber.add_client_error(
        "put_item",
        service_error_code="ConditionalCheckFailedException",
        expected_params=UPDATE_PARAMS,
    )

    assert not store.compare_and_set(updated, expected_sequence=1)


def test_invalid_next_sequence(stubbed_store):
    store, _ = stubbed_store

    with pytest.raises(StateStoreError):
        store.compare_and_set(STATE, expected_sequence=4)


def test_read_access_denied(stubbed_store):
    store, stubber = stubbed_store

    stubber.add_client_error(
        "get_item",
        service_error_code="AccessDeniedException",
        expected_params=READ_PARAMS,
    )

    with pytest.raises(StateStoreError):
        store.load("demo-api")


def test_write_access_denied(stubbed_store):
    store, stubber = stubbed_store

    stubber.add_client_error(
        "put_item",
        service_error_code="AccessDeniedException",
        expected_params=CREATE_PARAMS,
    )

    with pytest.raises(StateStoreError):
        store.compare_and_set(STATE, expected_sequence=None)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("phase", {"S": "INVALID"}),
        ("last_sequence", {"N": "1.5"}),
        ("failure_streak", {"N": "-1"}),
        ("monitor_id", {"S": "different-api"}),
        ("last_event_id", {"NULL": True}),
    ],
)
def test_corrupted_persisted_state(stubbed_store, field, value):
    store, stubber = stubbed_store

    item = {**ITEM, field: value}

    stubber.add_response(
        "get_item",
        {"Item": item},
        READ_PARAMS,
    )

    with pytest.raises(StateStoreError):
        store.load("demo-api")


def observation_body():
    observation = Observation(
        schema_version=1,
        monitor_id="demo-api",
        event_id="event-1",
        sequence=1,
        checked_at="2026-12-12T10:00:00Z",
        status="unhealthy",
        http_status=503,
        latency_ms=12.5,
        error_type=None,
    )

    return json.dumps(
        {
            "source": EVENT_SOURCE,
            "detail-type": DETAIL_TYPE,
            "detail": asdict(observation),
        }
    )


def test_lambda_handler_with_dynamodb(stubbed_store, monkeypatch):
    store, stubber = stubbed_store

    monkeypatch.setattr(handler, "get_store", lambda: store)

    stubber.add_response("get_item", {}, READ_PARAMS)

    stubber.add_response("put_item", {}, CREATE_PARAMS)

    response = handler.lambda_handler(
        {
            "Records": [
                {
                    "messageId": "valid-message",
                    "body": observation_body(),
                },
                {
                    "messageId": "invalid-message",
                    "body": "invalid JSON",
                },
            ]
        },
        None,
    )

    assert response == {"batchItemFailures": [{"itemIdentifier": "invalid-message"}]}


def test_lambda_reports_database_failure(stubbed_store, monkeypatch):
    store, stubber = stubbed_store

    monkeypatch.setattr(handler, "get_store", lambda: store)

    stubber.add_client_error(
        "get_item",
        service_error_code="AccessDeniedException",
        expected_params=READ_PARAMS,
    )

    response = handler.lambda_handler(
        {
            "Records": [
                {
                    "messageId": "retry-message",
                    "body": observation_body(),
                }
            ]
        },
        None,
    )

    assert response == {"batchItemFailures": [{"itemIdentifier": "retry-message"}]}
