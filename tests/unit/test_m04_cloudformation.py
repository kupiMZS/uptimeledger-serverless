"""Offline verification of the M04 serverless infrastructure."""

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]


def ref(name):
    return {"Ref": name}


def arn(name):
    return {"Fn::GetAtt": [name, "Arn"]}


@pytest.fixture
def resources():
    path = ROOT / "infrastructure/cloudformation/m04-pipeline.yaml"

    return yaml.safe_load(path.read_text())["Resources"]


def test_exact_resource_inventory(resources):
    assert set(resources) == {
        "MonitoringEventBus",
        "ProcessingQueue",
        "ProcessingDeadLetterQueue",
        "RoutingDeadLetterQueue",
        "MonitorStateTable",
        "ObservationRoutingRule",
        "EventBridgeQueuePolicy",
        "ProcessorLogGroup",
        "ProcessorRole",
        "ProcessorFunction",
        "ProcessorEventSourceMapping",
    }


def test_disposable_resource_policies(resources):
    for item in resources.values():
        assert item["DeletionPolicy"] == "Delete"
        assert item["UpdateReplacePolicy"] == "Delete"


def test_event_routing(resources):
    rule = resources["ObservationRoutingRule"]["Properties"]

    assert rule["EventBusName"] == ref("MonitoringEventBus")

    assert rule["EventPattern"] == {
        "source": ["uptimeledger.monitoring"],
        "detail-type": ["HealthObservation"],
    }

    (target,) = rule["Targets"]

    assert target["Arn"] == arn("ProcessingQueue")

    assert target["DeadLetterConfig"]["Arn"] == arn("RoutingDeadLetterQueue")


def test_queue_encryption(resources):
    for item in resources.values():
        if item["Type"] == "AWS::SQS::Queue":
            assert item["Properties"]["SqsManagedSseEnabled"] is True


def test_processing_redrive(resources):
    queue = resources["ProcessingQueue"]["Properties"]

    assert queue["RedrivePolicy"] == {
        "deadLetterTargetArn": arn("ProcessingDeadLetterQueue"),
        "maxReceiveCount": 5,
    }


def test_visibility_timeout(resources):
    queue = resources["ProcessingQueue"]["Properties"]
    function = resources["ProcessorFunction"]["Properties"]

    assert queue["VisibilityTimeout"] >= 6 * function["Timeout"]


def test_eventbridge_queue_policy(resources):
    policy = resources["EventBridgeQueuePolicy"]["Properties"]

    assert policy["Queues"] == [
        ref("ProcessingQueue"),
        ref("RoutingDeadLetterQueue"),
    ]

    statements = policy["PolicyDocument"]["Statement"]

    assert len(statements) == 2

    for statement, queue in zip(
        statements,
        ("ProcessingQueue", "RoutingDeadLetterQueue"),
        strict=True,
    ):
        assert statement["Effect"] == "Allow"

        assert statement["Principal"] == {
            "Service": "events.amazonaws.com",
        }

        assert statement["Action"] == "sqs:SendMessage"
        assert statement["Resource"] == arn(queue)

        assert statement["Condition"] == {
            "ArnEquals": {
                "aws:SourceArn": arn("ObservationRoutingRule"),
            }
        }


def test_lambda_configuration(resources):
    function = resources["ProcessorFunction"]["Properties"]

    assert function["Runtime"] == "python3.15"
    assert function["Architectures"] == ["x86_64"]

    assert function["Handler"] == ("uptimeledger.lambda_handler.lambda_handler")

    assert function["Role"] == arn("ProcessorRole")

    assert function["Environment"]["Variables"] == {
        "STATE_TABLE_NAME": ref("MonitorStateTable"),
    }

    assert function["Code"] == {
        "S3Bucket": ref("LambdaCodeBucket"),
        "S3Key": ref("LambdaCodeKey"),
    }


def test_partial_batch_response_mapping(resources):
    mapping = resources["ProcessorEventSourceMapping"]["Properties"]

    assert mapping["EventSourceArn"] == arn("ProcessingQueue")
    assert mapping["FunctionName"] == ref("ProcessorFunction")
    assert mapping["FunctionResponseTypes"] == ["ReportBatchItemFailures"]
    assert mapping["BatchSize"] == 5
    assert mapping["Enabled"] is True


def test_concurrency_limits(resources):
    function = resources["ProcessorFunction"]["Properties"]
    mapping = resources["ProcessorEventSourceMapping"]["Properties"]

    assert function["ReservedConcurrentExecutions"] == 2

    assert mapping["ScalingConfig"]["MaximumConcurrency"] == 2


def test_runtime_role_trust(resources):
    role = resources["ProcessorRole"]["Properties"]

    assert role["AssumeRolePolicyDocument"]["Statement"] == [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "lambda.amazonaws.com",
            },
            "Action": "sts:AssumeRole",
        }
    ]

    assert "ManagedPolicyArns" not in role


def test_runtime_role_permissions(resources):
    role = resources["ProcessorRole"]["Properties"]

    statements = role["Policies"][0]["PolicyDocument"]["Statement"]

    assert len(statements) == 3

    queue, table, logs = statements

    assert queue["Resource"] == arn("ProcessingQueue")

    assert set(queue["Action"]) == {
        "sqs:ReceiveMessage",
        "sqs:DeleteMessage",
        "sqs:GetQueueAttributes",
    }

    assert table["Resource"] == arn("MonitorStateTable")

    assert set(table["Action"]) == {
        "dynamodb:GetItem",
        "dynamodb:PutItem",
    }

    assert set(logs["Action"]) == {
        "logs:CreateLogStream",
        "logs:PutLogEvents",
    }

    for statement in statements:
        assert statement["Resource"] != "*"
        assert all("*" not in action for action in statement["Action"])


def test_log_retention(resources):
    log = resources["ProcessorLogGroup"]["Properties"]

    assert log["RetentionInDays"] == 7

    assert resources["ProcessorFunction"]["DependsOn"] == ("ProcessorLogGroup")


def test_dynamodb_configuration(resources):
    table = resources["MonitorStateTable"]["Properties"]

    assert table["BillingMode"] == "PAY_PER_REQUEST"

    assert table["KeySchema"] == [
        {
            "AttributeName": "monitor_id",
            "KeyType": "HASH",
        }
    ]

    assert table["DeletionProtectionEnabled"] is False
