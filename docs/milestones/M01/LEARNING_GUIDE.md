# 📖 Milestone 1 — Learn the HTTP Monitoring Engine

**Level:** Beginner to Intermediate

**Goal:** Understand not only how the code works,
but why each component exists.

## 1. The Problem

Imagine that your company operates an API.

A customer says the API is unavailable.

How can an engineer check whether the API is responding?

UptimeLedger's first component solves this basic problem
by sending an HTTP request and recording the outcome.

## 2. HTTP Requests and Responses

~~~mermaid
sequenceDiagram
    participant C as UptimeLedger Checker
    participant A as Local API
    C->>A: HTTP GET /healthy
    A-->>C: HTTP 200 OK
    C->>C: Measure latency
    C->>C: Classify as healthy
    C-->>C: Create CheckResult
~~~

HTTP stands for Hypertext Transfer Protocol.

A client sends a request to a server, and the server
returns a response containing a status code.

### Important HTTP status codes

| Code | Meaning | M01 classification |
|---|---|---|
| 200 | Request succeeded | Healthy |
| 204 | Success with no response body | Healthy |
| 301 | Resource redirect | Unhealthy |
| 404 | Resource not found | Unhealthy |
| 503 | Service unavailable | Unhealthy |

Our current checker treats all 2xx responses as healthy.

This is a simple initial policy. Real monitoring systems
may define success differently for different services.

## 3. Understanding CheckResult

The checker returns a Python dataclass containing:

| Field | Meaning |
|---|---|
| monitor_id | Name of the monitored service |
| checked_at | Timestamp when the check started |
| status | Healthy or unhealthy |
| http_status | HTTP response code, when available |
| latency_ms | Elapsed time in milliseconds |
| error_type | Timeout, network error or null |

Why use a dataclass?

A dataclass gives related information a consistent
structure instead of passing unrelated variables
around the application.

`frozen=True` makes the result immutable.

## 4. Understanding Response Latency

The checker measures how long the operation takes.

Formula:

    latency_ms = (finish - start) * 1000

Python uses `time.perf_counter()` for elapsed-time
measurements.

The checker uses UTC for timestamps so observations
from different systems can later be compared.

A timeout is not necessarily an exact upper bound
on total process execution time.

## 5. What Happens During a Failure?

~~~mermaid
flowchart TD
    A["Send HTTP Request"] --> B{"What happened?"}
    B -->|"HTTP 2xx"| C["Healthy"]
    B -->|"Other HTTP status"| D["Unhealthy"]
    B -->|"Timeout"| E["Unhealthy: timeout"]
    B -->|"Connection error"| F["Unhealthy: network_error"]
    C --> G["Structured CheckResult"]
    D --> G
    E --> G
    F --> G
~~~

The error_type field helps distinguish an HTTP error
response from a failure to receive a response at all.

## 6. CLI Exit Codes

| Exit code | Meaning |
|---|---|
| 0 | Successful health check |
| 1 | Unhealthy observation |
| 2 | Invalid CLI arguments |

Exit codes are useful in shell scripts and future
automation workflows.

## 7. Try It Yourself

Start the controlled local API:

~~~bash
uv run python scripts/local_demo_server.py
~~~

In a separate terminal, run:

~~~bash
uv run uptimeledger \
  --monitor-id demo-api \
  --url http://127.0.0.1:8765/healthy
~~~

To test a failure:

~~~bash
uv run uptimeledger \
  --monitor-id demo-api \
  --url http://127.0.0.1:8765/unhealthy

echo $?
~~~

Stop the demo server with Ctrl+C.

## 8. Understanding Software Testing

### Unit Testing

Unit tests isolate small pieces of application logic.

We use HTTPX MockTransport to generate predefined
HTTP responses without a real HTTP server.

### Integration Testing

Integration tests combine multiple actual components.

Our integration tests start a local HTTP server and
send real requests through the checker.

### CLI Testing

CLI tests verify user arguments, JSON output
and exit-code behavior.

## 9. Verified Milestone 1 Results

- 25 automated tests passed
- Four live demonstration scenarios verified
- Ruff linting passed
- Ruff formatting passed

See the completion report and evidence directory
for the recorded details.

These results do not establish production readiness
or 100% test coverage.

## 10. Security Considerations

M01 intentionally accepts only the loopback hostname
127.0.0.1 for its controlled exercises.

Redirect following is disabled.

Later cloud milestones will need stronger input
validation and an authorized HTTPS allowlist.

## 11. Interview Preparation

### Why did you use HTTPX?

It provides an HTTP client with convenient request,
response, exception and testing APIs.

### Why did you use pytest?

To automate verification and detect regressions.

### Why did you separate checker.py and cli.py?

The checker handles monitoring logic.

The CLI handles user interaction and output.

This separation improves testability and reuse.

### Why is an HTTP 503 response different from a timeout?

HTTP 503 means the server returned an HTTP response.

A timeout means the checker did not receive the expected
response within the configured timeout conditions.

### Why is a failed check not automatically an incident?

Individual checks can fail temporarily.

A future incident state machine will evaluate multiple
observations before confirming an outage.

## 12. Learning Outcome

After completing M01, you should be able to explain:

- HTTP requests and response codes
- Python dataclasses
- Function parameters and return values
- Exception handling
- Latency measurement
- CLI exit codes
- Unit versus integration testing
- Requirements traceability
- Software Quality Assurance
