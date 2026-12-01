"""Integration verification for M01 checker and M02 incident engine."""

import httpx

from uptimeledger.checker import check_endpoint
from uptimeledger.incident import (
    Phase,
    from_check_result,
    initial_state,
    transition,
)


def test_m01_checkresult_flows_into_m02():
    transport = httpx.MockTransport(lambda request: httpx.Response(503))

    with httpx.Client(transport=transport) as client:
        check = check_endpoint(
            "demo-api",
            "http://127.0.0.1:8765/unhealthy",
            client=client,
        )

    observation = from_check_result(
        check,
        event_id="integration-1",
        sequence=1,
    )

    result = transition(
        initial_state("demo-api"),
        observation,
    )

    assert check.status == "unhealthy"
    assert observation.http_status == 503
    assert result.state.phase is Phase.SUSPECT
    assert not result.signals
