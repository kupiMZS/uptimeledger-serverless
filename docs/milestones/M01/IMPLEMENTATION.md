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
