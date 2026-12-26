"""DynamoDB persistence for UptimeLedger incident state."""

from dataclasses import asdict
from decimal import Decimal

from boto3.dynamodb.types import TypeDeserializer, TypeSerializer
from botocore.exceptions import BotoCoreError, ClientError

from uptimeledger.incident import (
    IncidentState,
    Phase,
    validate_state,
)
from uptimeledger.processor import StateStoreError


def _encode_state(state: IncidentState) -> dict:
    """Convert incident state into DynamoDB attributes."""

    validate_state(state)

    data = asdict(state)
    data["phase"] = state.phase.value

    serializer = TypeSerializer()

    return {key: serializer.serialize(value) for key, value in data.items()}


def _decode_state(item: dict) -> IncidentState:
    """Reconstruct and validate persisted incident state."""

    deserializer = TypeDeserializer()

    try:
        data = {key: deserializer.deserialize(value) for key, value in item.items()}

        for field in (
            "failure_streak",
            "success_streak",
            "last_sequence",
        ):
            value = data[field]

            if (
                not isinstance(value, Decimal)
                or not value.is_finite()
                or value != value.to_integral_value()
            ):
                raise ValueError("Invalid stored integer")

            data[field] = int(value)

        data["phase"] = Phase(data["phase"])

        state = IncidentState(**data)
        validate_state(state)

    except (KeyError, TypeError, ValueError, ArithmeticError) as exc:
        raise StateStoreError("Invalid persisted incident state") from exc

    return state


class DynamoDBStateStore:
    """Persist incident state using conditional DynamoDB writes."""

    def __init__(self, client, table_name: str):
        if not isinstance(table_name, str) or not table_name.strip():
            raise ValueError("State table name is required")

        self.client = client
        self.table_name = table_name

    def load(self, monitor_id: str) -> IncidentState | None:
        """Read the latest committed monitor state."""

        try:
            response = self.client.get_item(
                TableName=self.table_name,
                Key={
                    "monitor_id": {"S": monitor_id},
                },
                ConsistentRead=True,
            )

        except (ClientError, BotoCoreError) as exc:
            raise StateStoreError("DynamoDB read failed") from exc

        if "Item" not in response:
            return None

        state = _decode_state(response["Item"])

        if state.monitor_id != monitor_id:
            raise StateStoreError("Persisted monitor identity mismatch")

        return state

    def compare_and_set(
        self,
        state: IncidentState,
        *,
        expected_sequence: int | None,
    ) -> bool:
        """Write the next state only when its predecessor matches."""

        validate_state(state)

        previous = 0 if expected_sequence is None else expected_sequence

        if (
            type(previous) is not int
            or previous < 0
            or state.last_sequence != previous + 1
        ):
            raise StateStoreError("Invalid conditional state transition")

        params = {
            "TableName": self.table_name,
            "Item": _encode_state(state),
        }

        if expected_sequence is None:
            params.update(
                ConditionExpression="attribute_not_exists(#pk)",
                ExpressionAttributeNames={
                    "#pk": "monitor_id",
                },
            )
        else:
            params.update(
                ConditionExpression="#seq = :expected",
                ExpressionAttributeNames={
                    "#seq": "last_sequence",
                },
                ExpressionAttributeValues={
                    ":expected": {
                        "N": str(expected_sequence),
                    },
                },
            )

        try:
            self.client.put_item(**params)

        except ClientError as exc:
            if exc.response["Error"]["Code"] == "ConditionalCheckFailedException":
                return False

            raise StateStoreError("DynamoDB write failed") from exc

        except BotoCoreError as exc:
            raise StateStoreError("DynamoDB client operation failed") from exc

        return True
