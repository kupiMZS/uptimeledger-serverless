"""Static security regression checks for M04 IAM drafts."""

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
IAM = ROOT / "infrastructure/iam/m04"

REGION = "ap-south-1"
ACCOUNT = "ACCOUNT_ID"
STACK = "uptimeledger-m04-dev"

ROLE = f"arn:aws:iam::{ACCOUNT}:role/{STACK}-processor-role"
BOUNDARY = f"arn:aws:iam::{ACCOUNT}:policy/{STACK}-processor-boundary"

EXPECTED_FILES = {
    "artifact-cleanup.DRAFT.json",
    "artifact-inspection.DRAFT.json",
    "artifact-upload.DRAFT.json",
    "caller-changeset.DRAFT.json",
    "caller.DRAFT.json",
    "caller-execute.DRAFT.json",
    "caller-inspection.DRAFT.json",
    "caller-teardown.DRAFT.json",
    "deployer-trust.DRAFT.json",
    "execution-trust.DRAFT.json",
    "execution.DRAFT.json",
    "processor-boundary.DRAFT.json",
    "publisher.DRAFT.json",
}


def statements(name):
    policy = json.loads((IAM / name).read_text())
    return policy["Statement"]


def actions(name):
    result = set()

    for statement in statements(name):
        values = statement["Action"]
        result.update([values] if isinstance(values, str) else values)

    return result


def test_policy_inventory():
    assert {path.name for path in IAM.glob("*.json")} == EXPECTED_FILES

    for name in EXPECTED_FILES:
        policy = json.loads((IAM / name).read_text())
        assert policy["Version"] == "2012-10-17"
        assert policy["Statement"]


def test_no_wildcard_actions():
    for name in EXPECTED_FILES:
        assert all("*" not in action for action in actions(name))


def test_no_unrestricted_cloudformation_mutations():
    forbidden = {
        "cloudformation:CreateStack",
        "cloudformation:UpdateStack",
    }

    for name in EXPECTED_FILES:
        assert actions(name).isdisjoint(forbidden)


def test_cloudformation_stage_separation():
    stages = {
        "caller-changeset.DRAFT.json": "cloudformation:CreateChangeSet",
        "caller-execute.DRAFT.json": "cloudformation:ExecuteChangeSet",
        "caller-teardown.DRAFT.json": "cloudformation:DeleteStack",
    }

    mutations = set(stages.values())

    assert actions("caller.DRAFT.json").isdisjoint(mutations)

    for name, required_action in stages.items():
        assert actions(name) & mutations == {required_action}


def test_deployer_trust_requires_mfa():
    trust = statements("deployer-trust.DRAFT.json")

    assert len(trust) == 1
    assert trust[0]["Principal"]["AWS"] == (
        "arn:aws:iam::ACCOUNT_ID:user/uptimeledger-m03-operator"
    )
    assert trust[0]["Action"] == "sts:AssumeRole"
    assert trust[0]["Condition"]["Bool"] == {"aws:MultiFactorAuthPresent": "true"}


def test_execution_role_cannot_remove_runtime_boundary():
    policy_actions = actions("execution.DRAFT.json")

    forbidden = {
        "iam:CreatePolicy",
        "iam:CreatePolicyVersion",
        "iam:SetDefaultPolicyVersion",
        "iam:DeletePolicy",
        "iam:AttachRolePolicy",
        "iam:DeleteRolePermissionsBoundary",
        "iam:PutRolePermissionsBoundary",
        "iam:UpdateAssumeRolePolicy",
    }

    assert policy_actions.isdisjoint(forbidden)

    for statement in statements("execution.DRAFT.json"):
        if {"iam:CreateRole", "iam:PutRolePolicy"} & set(statement["Action"]):
            assert statement["Resource"] == ROLE
            assert statement["Condition"]["ArnEquals"] == {
                "iam:PermissionsBoundary": BOUNDARY
            }


def test_runtime_boundary_matches_template():
    template_path = ROOT / "infrastructure/cloudformation/m04-pipeline.yaml"
    template = yaml.safe_load(template_path.read_text())

    properties = template["Resources"]["ProcessorRole"]["Properties"]

    assert properties["PermissionsBoundary"]["Fn::Sub"] == (
        "arn:${AWS::Partition}:iam::${AWS::AccountId}:"
        "policy/${AWS::StackName}-processor-boundary"
    )

    inline = properties["Policies"][0]["PolicyDocument"]["Statement"]

    mapping = {
        "ProcessingQueue": f"arn:aws:sqs:{REGION}:{ACCOUNT}:{STACK}-processing",
        "MonitorStateTable": (
            f"arn:aws:dynamodb:{REGION}:{ACCOUNT}:table/{STACK}-monitor-state"
        ),
    }

    expected = set()

    for statement in inline:
        resource = statement["Resource"]

        if "Fn::GetAtt" in resource:
            resource = mapping[resource["Fn::GetAtt"][0]]
        else:
            resource = resource["Fn::Sub"]

            for variable, value in {
                "${AWS::Partition}": "aws",
                "${AWS::Region}": REGION,
                "${AWS::AccountId}": ACCOUNT,
                "${AWS::StackName}": STACK,
            }.items():
                resource = resource.replace(variable, value)

        expected.add((tuple(sorted(statement["Action"])), resource))

    actual = {
        (tuple(sorted(statement["Action"])), statement["Resource"])
        for statement in statements("processor-boundary.DRAFT.json")
    }

    assert actual == expected
    assert len(actions("processor-boundary.DRAFT.json")) == 7


def test_publisher_scope():
    policy = statements("publisher.DRAFT.json")

    assert len(policy) == 1
    assert actions("publisher.DRAFT.json") == {"events:PutEvents"}
    assert policy[0]["Resource"] == (
        f"arn:aws:events:{REGION}:{ACCOUNT}:event-bus/{STACK}-events"
    )
    assert policy[0]["Condition"]["ForAllValues:StringEquals"] == {
        "events:source": ["uptimeledger.monitoring"],
        "events:detail-type": ["HealthObservation"],
    }


def test_artifact_permission_separation():
    assert actions("artifact-upload.DRAFT.json") == {"s3:PutObject"}
    assert actions("artifact-cleanup.DRAFT.json") == {"s3:DeleteObject"}

    upload = statements("artifact-upload.DRAFT.json")[0]
    cleanup = statements("artifact-cleanup.DRAFT.json")[0]

    assert upload["Resource"] == cleanup["Resource"]
    assert upload["Condition"]["Null"] == {"s3:if-none-match": "false"}

    assert any(
        statement["Action"] == ["s3:GetObject"]
        and statement["Resource"] == upload["Resource"]
        for statement in statements("execution.DRAFT.json")
    )
