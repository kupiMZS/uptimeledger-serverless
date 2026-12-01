"""Automated tests for the HTTP monitoring engine."""

import httpx
import pytest

from uptimeledger.checker import check_endpoint

URL = "http://127.0.0.1:8765/healthy"


def test_http_200_is_healthy():
    transport = httpx.MockTransport(lambda request: httpx.Response(200))

    with httpx.Client(transport=transport) as client:
        result = check_endpoint("demo", URL, client=client)

    assert result.status == "healthy"
    assert result.http_status == 200
    assert result.error_type is None


def test_http_204_is_healthy():
    transport = httpx.MockTransport(lambda request: httpx.Response(204))

    with httpx.Client(transport=transport) as client:
        result = check_endpoint("demo", URL, client=client)

    assert result.status == "healthy"
    assert result.http_status == 204


@pytest.mark.parametrize("status_code", [301, 404, 503])
def test_non_success_responses(status_code):
    transport = httpx.MockTransport(lambda request: httpx.Response(status_code))

    with httpx.Client(transport=transport) as client:
        result = check_endpoint("demo", URL, client=client)

    assert result.status == "unhealthy"
    assert result.http_status == status_code


def test_timeout():
    def handler(request):
        raise httpx.ReadTimeout(
            "Simulated timeout",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with httpx.Client(transport=transport) as client:
        result = check_endpoint("demo", URL, client=client)

    assert result.status == "unhealthy"
    assert result.http_status is None
    assert result.error_type == "timeout"


def test_connection_failure():
    def handler(request):
        raise httpx.ConnectError(
            "Simulated connection failure",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with httpx.Client(transport=transport) as client:
        result = check_endpoint("demo", URL, client=client)

    assert result.status == "unhealthy"
    assert result.error_type == "network_error"


@pytest.mark.parametrize(
    "url",
    [
        "http://example.com",
        "https://127.0.0.1",
        "file:///tmp/test",
        "http://127.0.0.1:99999",
        "http://127.0.0.1.evil.test",
    ],
)
def test_invalid_urls_are_rejected(url):
    with pytest.raises(ValueError):
        check_endpoint("demo", url)


def test_invalid_configuration():
    with pytest.raises(ValueError):
        check_endpoint("", URL)

    with pytest.raises(ValueError):
        check_endpoint("demo", URL, timeout_seconds=0)


def test_structured_result():
    transport = httpx.MockTransport(lambda request: httpx.Response(200))

    with httpx.Client(transport=transport) as client:
        result = check_endpoint("demo", URL, client=client)

    assert result.monitor_id == "demo"
    assert result.checked_at.endswith("Z")
    assert result.latency_ms >= 0
    assert isinstance(result.latency_ms, float)
