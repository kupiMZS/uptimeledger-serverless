"""M03 offline infrastructure requirements verification."""

import re
from pathlib import Path

import pytest
import yaml

TEMPLATE_PATH = Path("infrastructure/cloudformation/m03-core.yaml")

EXPECTED_TYPES = {
    "MonitoringEventBus": "AWS::Events::EventBus",
    "ProcessingQueue": "AWS::SQS::Queue",
    "ProcessingDeadLetterQueue": "AWS::SQS::Queue",
    "MonitorStateTable": "AWS::DynamoDB::Table",
}


@pytest.fixture(scope="module")
def template():
    with TEMPLATE_PATH.open(encoding="utf-8") as source:
        document = yaml.safe_load(source)

    assert isinstance(document, dict)
    return document


def resource(template, name):
    return template["Resources"][name]


def properties(template, name):
    return resource(template, name)["Properties"]


def test_tc_m3_01_template_parses(template):
    assert template["AWSTemplateFormatVersion"] == "2010-09-09"
    assert isinstance(template["Resources"], dict)


def test_tc_m3_02_only_approved_resources(template):
    resources = template["Resources"]

    assert set(resources) == set(EXPECTED_TYPES)

    for name, expected_type in EXPECTED_TYPES.items():
        assert resources[name]["Type"] == expected_type


def test_tc_m3_03_custom_event_bus(template):
    bus = properties(template, "MonitoringEventBus")

    assert bus["Name"] == {"Fn::Sub": "${AWS::StackName}-events"}
    assert "Policy" not in bus


def test_tc_m3_04_processing_queue(template):
    queue = properties(template, "ProcessingQueue")

    assert queue["QueueName"] == {"Fn::Sub": "${AWS::StackName}-processing"}
    assert queue.get("FifoQueue", False) is False
    assert queue["VisibilityTimeout"] == 60


def test_tc_m3_05_dead_letter_queue(template):
    dlq = properties(template, "ProcessingDeadLetterQueue")

    assert dlq["QueueName"] == {"Fn::Sub": "${AWS::StackName}-dlq"}
    assert dlq["MessageRetentionPeriod"] == 1209600
    assert dlq.get("FifoQueue", False) is False


def test_tc_m3_06_redrive_policy(template):
    policy = properties(template, "ProcessingQueue")["RedrivePolicy"]

    assert policy["deadLetterTargetArn"] == {
        "Fn::GetAtt": [
            "ProcessingDeadLetterQueue",
            "Arn",
        ]
    }

    assert policy["maxReceiveCount"] == 3


def test_tc_m3_07_queue_encryption(template):
    for name in (
        "ProcessingQueue",
        "ProcessingDeadLetterQueue",
    ):
        queue = properties(template, name)
        assert queue["SqsManagedSseEnabled"] is True
        assert "KmsMasterKeyId" not in queue


def test_tc_m3_08_dynamodb_configuration(template):
    table = properties(template, "MonitorStateTable")

    assert table["BillingMode"] == "PAY_PER_REQUEST"
    assert table["AttributeDefinitions"] == [
        {
            "AttributeName": "monitor_id",
            "AttributeType": "S",
        }
    ]
    assert table["KeySchema"] == [
        {
            "AttributeName": "monitor_id",
            "KeyType": "HASH",
        }
    ]

    # AWS-owned encryption is the default.
    assert "SSESpecification" not in table
    assert "ProvisionedThroughput" not in table


def test_tc_m3_09_nonsensitive_outputs(template):
    expected = {
        "EventBusName",
        "EventBusArn",
        "ProcessingQueueUrl",
        "ProcessingQueueArn",
        "DeadLetterQueueUrl",
        "DeadLetterQueueArn",
        "StateTableName",
        "StateTableArn",
    }

    assert set(template["Outputs"]) == expected

    for name, output in template["Outputs"].items():
        assert "Value" in output
        assert "secret" not in name.lower()
        assert "password" not in name.lower()


def test_tc_m3_10_environment_and_names(template):
    parameter = template["Parameters"]["Environment"]

    assert parameter["Type"] == "String"
    assert parameter["Default"] == "dev"
    assert parameter["AllowedValues"] == [
        "dev",
        "test",
    ]

    for name in EXPECTED_TYPES:
        value = properties(template, name)
        name_key = (
            "TableName"
            if name == "MonitorStateTable"
            else "QueueName"
            if "Queue" in name
            else "Name"
        )

        assert value[name_key]["Fn::Sub"].startswith("${AWS::StackName}-")


def test_tc_m3_11_no_active_workloads(template):
    resource_types = {item["Type"] for item in template["Resources"].values()}

    forbidden = {
        "AWS::Lambda::Function",
        "AWS::Events::Rule",
        "AWS::Scheduler::Schedule",
        "AWS::SNS::Topic",
        "AWS::SQS::QueuePolicy",
    }

    assert resource_types.isdisjoint(forbidden)


def test_tc_m3_12_no_public_permissions(template):
    content = TEMPLATE_PATH.read_text(encoding="utf-8")

    assert "Principal:" not in content
    assert "Action: '*'" not in content
    assert 'Action: "*"' not in content
    assert "AWS::IAM::" not in content

    assert "Policy" not in properties(template, "MonitoringEventBus")


def test_tc_m3_13_disposable_resources(template):
    for item in template["Resources"].values():
        assert item["DeletionPolicy"] == "Delete"
        assert item["UpdateReplacePolicy"] == "Delete"

    table = properties(template, "MonitorStateTable")
    assert table["DeletionProtectionEnabled"] is False

    assert table["PointInTimeRecoverySpecification"] == {
        "PointInTimeRecoveryEnabled": False
    }


def test_tc_m3_14_resource_tags(template):
    for name in EXPECTED_TYPES:
        tags = {
            item["Key"]: item["Value"] for item in properties(template, name)["Tags"]
        }

        assert tags["Project"] == "UptimeLedger"
        assert tags["Milestone"] == "M03"
        assert tags["Environment"] == {"Ref": "Environment"}


def test_tc_m3_15_no_embedded_credentials():
    content = TEMPLATE_PATH.read_text(encoding="utf-8")

    assert not re.search(
        r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
        content,
    )

    assert "BEGIN PRIVATE KEY" not in content
    assert "aws_secret_access_key" not in content.lower()
    assert "password:" not in content.lower()
