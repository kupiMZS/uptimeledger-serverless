# UptimeLedger — M01 Technical Implementation

## 1. Objective

Build and validate a local HTTP monitoring engine before
introducing AWS infrastructure.

## 2. Development Environment

- Ubuntu 26.04.1 LTS
- Python 3.15.2
- uv project and dependency manager
- HTTPX HTTP client
- pytest test framework
- Ruff linting and formatting
- Git and GitHub CLI

## 3. Architecture

~~~mermaid
flowchart TD
    A["CLI Arguments"] --> B["Input Validation"]
    B --> C["HTTP Checker"]
    C --> D["Local HTTP Server"]
    D --> E["Response or Exception"]
    E --> F["CheckResult Dataclass"]
    F --> G["JSON Output"]
    G --> H["Process Exit Code"]
    T["pytest"] -.-> C
~~~

## 4. Source Code

### checker.py

Contains the core monitoring engine.

CheckResult is an immutable dataclass representing
one monitoring observation.

Its fields are:

- monitor_id: identifier of the monitored service
- checked_at: UTC observation start timestamp
- status: healthy or unhealthy
- http_status: HTTP response code, if available
- latency_ms: elapsed time in milliseconds
- error_type: timeout, network_error or null

check_endpoint() validates input, executes the request,
classifies its result and returns CheckResult.

### cli.py

Provides command-line access to the checker.

Arguments:

- --monitor-id: service identifier
- --url: permitted local HTTP URL
- --timeout: request timeout in seconds

Exit codes:

- 0: healthy HTTP response
- 1: unhealthy observation
- 2: invalid command-line input

### local_demo_server.py

Implements a controlled local demonstration API.

Endpoints:

- /healthy: HTTP 200
- /unhealthy: HTTP 503
- /redirect: HTTP 302
- /slow: delayed HTTP 200
- Unknown paths: HTTP 404

### capture-m1-demo.py

Runs the live CLI against a temporary HTTP server.

Verifies four scenarios and records actual JSON results.

### capture-m1-evidence.sh

Collects Python version information, pytest results,
Ruff lint output and formatting verification.

## 5. HTTP Classification

For Milestone 1:

- HTTP 2xx: healthy
- Other HTTP status classes: unhealthy
- Timeout: unhealthy with timeout error
- Request-level network failure: unhealthy with network_error

Redirects are not automatically followed.

A single unhealthy check is not a confirmed incident.
Consecutive-failure rules belong to Milestone 2.

## 6. Response Latency

The code uses time.perf_counter().

Formula:

latency_ms = (finish - start) * 1000

The value includes HTTP client setup where applicable.

The configured HTTPX timeout is not a strict limit on
total wall-clock execution time.

## 7. Automated Testing

Unit tests verify individual checker and CLI behavior.

HTTPX MockTransport simulates responses and exceptions
without opening network connections.

Integration tests start a real HTTP server bound to
127.0.0.1 on an available temporary port.

Subprocess tests verify real CLI execution and exit codes.

## 8. Security

Only HTTP URLs with hostname 127.0.0.1 are permitted
in this milestone.

Automatic redirect following is disabled.

No remote production endpoint is monitored.

The current input policy is a learning-stage safeguard,
not a complete production SSRF defense.

## 9. Cloud Cost

The implementation and tests require no AWS resources.

This milestone does not deploy Lambda, DynamoDB,
EventBridge, S3, SQS or any other AWS resource.

## 10. Known Limitations

- No automatic scheduling
- No historical persistence
- No incident state machine
- No notification service
- No AWS deployment
- No production HTTPS endpoint configuration
- No multi-region availability measurement

## 11. Future Integration

Milestone 2 introduces event contracts and incident states.

Later milestones will connect the checker to AWS Lambda,
EventBridge, SQS, DynamoDB, SNS and reporting services.

## 12. Verification Evidence

See the evidence directory for actual test execution,
code-quality checks and live monitoring results.


## 13. Annotated source-code walkthrough

This section explains the actual current M01 implementation, not
hypothetical production AWS code. Use it alongside:

- [`checker.py`](../../../src/uptimeledger/checker.py)
- [`cli.py`](../../../src/uptimeledger/cli.py)
- [`local_demo_server.py`](../../../scripts/local_demo_server.py)
- [`test_checker.py`](../../../tests/unit/test_checker.py)

### 13.1 Validation happens before sending a request

```python
if not monitor_id.strip():
    raise ValueError("monitor_id must not be empty")
if timeout_seconds <= 0:
    raise ValueError("timeout_seconds must be positive")

parsed = urlsplit(url)
port = parsed.port
```

- `strip()` prevents an empty or whitespace-only monitor ID.
- `urlsplit()` separates the scheme, hostname, path, and port.
- Reading `parsed.port` can raise `ValueError` for invalid ports; the
  real checker handles this as invalid input.
- The remaining validation permits only the literal IPv4 loopback
  hostname `127.0.0.1`, the `http` scheme, and accepted port values.

This safeguard deliberately prevents the M01 exercise from checking
remote websites. It is **not** a complete production SSRF defense.

### 13.2 Time measurements and UTC timestamps

```python
started = perf_counter()
checked_at = datetime.now(UTC).isoformat().replace("+00:00", "Z")
```

- `perf_counter()` measures elapsed time; it is not a wall-clock date.
- `datetime.now(UTC)` creates an explicitly UTC-aware timestamp.
- The final `Z` denotes UTC in the serialized timestamp.
- The checker measures milliseconds by multiplying seconds by 1000.

### 13.3 HTTPX client ownership and dependency injection

```python
if client is None:
    with httpx.Client(trust_env=False, follow_redirects=False) as own_client:
        response = own_client.get(url, timeout=timeout_seconds)
else:
    response = client.get(url, timeout=timeout_seconds, follow_redirects=False)
```

- The default branch creates and closes its own client with `with`.
- The injected `client` lets unit tests provide `MockTransport` rather
  than contact a real server.
- `trust_env=False` in the owned-client path ignores proxy/environment
  configuration, which is useful in the controlled local exercise.
- `follow_redirects=False` prevents an HTTP 302 from being followed to
  another endpoint. The 302 itself is classified as unhealthy.
- An injected client is owned by its caller and is not closed here.

### 13.4 Mapping outcomes into a CheckResult

```python
http_status = response.status_code
if 200 <= http_status < 300:
    status = "healthy"
```

Responses outside the 200–299 range leave `status` as `unhealthy`.
Timeout exceptions set `error_type="timeout"`; other HTTPX request
errors set `error_type="network_error"`. If no response was received,
`http_status` remains `None`. This distinction helps debugging.

```mermaid
flowchart TD
    A[Validated GET request] --> B{Result}
    B -->|HTTP 2xx| C[healthy]
    B -->|Other HTTP code| D[unhealthy]
    B -->|TimeoutException| E[unhealthy + timeout]
    B -->|RequestError| F[unhealthy + network_error]
    C --> G[CheckResult]
    D --> G
    E --> G
    F --> G
```

### 13.5 Dataclass and CLI behavior

`@dataclass(frozen=True)` defines the immutable result container with
`monitor_id`, `checked_at`, `status`, `http_status`, `latency_ms`, and
`error_type` fields. The CLI converts that dataclass to a JSON-ready
mapping with `asdict(result)` and prints it using `json.dumps(...)`.

The CLI uses `argparse` to process `--monitor-id`, `--url`, and optional
`--timeout`. An invalid value triggers `parser.error(...)` (exit `2`).
A healthy observation returns `0`; an unhealthy observation returns `1`.

### 13.6 Real localhost versus mocked tests

```mermaid
sequenceDiagram
    participant P as pytest
    participant C as checker.py
    participant S as localhost demo server
    P->>C: check_endpoint(monitor_id, URL)
    C->>S: HTTP GET
    S-->>C: HTTP 200 / 503 / 302 / 404
    C-->>P: CheckResult
    P->>P: Assert status and health
```

- **Unit tests** inject `httpx.MockTransport`, allowing deterministic
  responses, timeouts, and connection errors without an actual socket.
- **Integration tests** run `ThreadingHTTPServer` on an ephemeral local
  port and call the real checker; CLI tests also use a subprocess.
- The standalone demo script verifies four scenarios and stores JSON
  evidence for later review.

## 14. Engineering limitations and follow-up

- Current policy deliberately supports only literal loopback HTTP URLs.
- `timeout_seconds <= 0` is checked, but non-finite floating-point values
  are not comprehensively validated; strengthen input validation before
  broader endpoint support.
- No code-coverage percentage was recorded for M01.
- No CI workflow or AWS infrastructure was deployed in this milestone.
- No scheduled checks, incident persistence, notification, or report
  generation exists yet.

Read the [detailed M01 test report](TEST_REPORT.md) for all 25 recorded
cases, then the [completion report](COMPLETION_REPORT.md) for acceptance.
