"""Tests for the UptimeLedger command-line interface."""

import json

import pytest

from uptimeledger import cli
from uptimeledger.checker import CheckResult

URL = "http://127.0.0.1:8765/healthy"


def sample_result(status: str) -> CheckResult:
    return CheckResult(
        monitor_id="demo",
        checked_at="2026-12-01T12:00:00Z",
        status=status,
        http_status=200 if status == "healthy" else 503,
        latency_ms=10.0,
        error_type=None,
    )


def test_cli_healthy(monkeypatch, capsys):
    monkeypatch.setattr(
        cli,
        "check_endpoint",
        lambda **kwargs: sample_result("healthy"),
    )

    exit_code = cli.main(["--monitor-id", "demo", "--url", URL])

    output = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert output["status"] == "healthy"
    assert output["monitor_id"] == "demo"


def test_cli_unhealthy(monkeypatch, capsys):
    monkeypatch.setattr(
        cli,
        "check_endpoint",
        lambda **kwargs: sample_result("unhealthy"),
    )

    exit_code = cli.main(["--monitor-id", "demo", "--url", URL])

    output = json.loads(capsys.readouterr().out)

    assert exit_code == 1
    assert output["http_status"] == 503


def test_cli_rejects_invalid_url():
    with pytest.raises(SystemExit) as exc:
        cli.main(
            [
                "--monitor-id",
                "demo",
                "--url",
                "http://example.com",
            ]
        )

    assert exc.value.code == 2
