"""HTTP monitoring engine for UptimeLedger Milestone 1."""

from dataclasses import dataclass
from datetime import UTC, datetime
from time import perf_counter
from urllib.parse import urlsplit

import httpx


@dataclass(frozen=True)
class CheckResult:
    """Structured result of a single HTTP health check."""

    monitor_id: str
    checked_at: str
    status: str
    http_status: int | None
    latency_ms: float
    error_type: str | None


def check_endpoint(
    monitor_id: str,
    url: str,
    timeout_seconds: float = 2.0,
    *,
    client: httpx.Client | None = None,
) -> CheckResult:
    """Check an approved localhost endpoint."""

    if not monitor_id.strip():
        raise ValueError("monitor_id must not be empty")

    if timeout_seconds <= 0:
        raise ValueError("timeout_seconds must be positive")

    try:
        parsed = urlsplit(url)
        port = parsed.port
    except ValueError as exc:
        raise ValueError("Invalid URL or port") from exc

    if (
        parsed.scheme != "http"
        or parsed.hostname != "127.0.0.1"
        or (port is not None and not 1 <= port <= 65535)
        or parsed.username is not None
        or parsed.password is not None
        or parsed.fragment
    ):
        raise ValueError("Milestone 1 permits only http://127.0.0.1 URLs")

    started = perf_counter()

    checked_at = datetime.now(UTC).isoformat().replace("+00:00", "Z")

    http_status = None
    error_type = None
    status = "unhealthy"

    try:
        if client is None:
            with httpx.Client(
                trust_env=False,
                follow_redirects=False,
            ) as own_client:
                response = own_client.get(
                    url,
                    timeout=timeout_seconds,
                )
        else:
            response = client.get(
                url,
                timeout=timeout_seconds,
                follow_redirects=False,
            )

        http_status = response.status_code

        if 200 <= http_status < 300:
            status = "healthy"

    except httpx.TimeoutException:
        error_type = "timeout"

    except httpx.RequestError:
        error_type = "network_error"

    latency_ms = round(
        (perf_counter() - started) * 1000,
        2,
    )

    return CheckResult(
        monitor_id=monitor_id,
        checked_at=checked_at,
        status=status,
        http_status=http_status,
        latency_ms=latency_ms,
        error_type=error_type,
    )
