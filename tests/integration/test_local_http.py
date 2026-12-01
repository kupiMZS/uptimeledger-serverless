"""Integration tests using the real localhost demo server."""

import json
import subprocess
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path
from runpy import run_path
from threading import Thread

import pytest

from uptimeledger.checker import check_endpoint


@pytest.fixture(scope="module")
def demo_url():
    """Start a real HTTP server on an available local port."""

    project_root = Path(__file__).resolve().parents[2]
    server_script = project_root / "scripts/local_demo_server.py"

    handler = run_path(str(server_script))["DemoHandler"]

    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = Thread(target=server.serve_forever, daemon=True)

    thread.start()

    try:
        port = server.server_address[1]
        yield f"http://127.0.0.1:{port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


@pytest.mark.parametrize(
    ("path", "expected_status", "expected_health"),
    [
        ("/healthy", 200, "healthy"),
        ("/unhealthy", 503, "unhealthy"),
        ("/redirect", 302, "unhealthy"),
        ("/missing", 404, "unhealthy"),
    ],
)
def test_real_http_responses(demo_url, path, expected_status, expected_health):
    result = check_endpoint("integration-api", demo_url + path)

    assert result.http_status == expected_status
    assert result.status == expected_health
    assert result.error_type is None


def test_real_http_timeout(demo_url):
    result = check_endpoint(
        "integration-api",
        demo_url + "/slow",
        timeout_seconds=0.05,
    )

    assert result.status == "unhealthy"
    assert result.http_status is None
    assert result.error_type == "timeout"


@pytest.mark.parametrize(
    ("path", "expected_exit"),
    [
        ("/healthy", 0),
        ("/unhealthy", 1),
    ],
)
def test_real_cli_execution(demo_url, path, expected_exit):
    process = subprocess.run(
        [
            sys.executable,
            "-m",
            "uptimeledger.cli",
            "--monitor-id",
            "integration-api",
            "--url",
            demo_url + path,
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=10,
    )

    result = json.loads(process.stdout)

    assert process.returncode == expected_exit
    assert result["monitor_id"] == "integration-api"
    assert result["status"] == ("healthy" if expected_exit == 0 else "unhealthy")
