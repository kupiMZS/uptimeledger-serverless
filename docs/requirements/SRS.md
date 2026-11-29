# UptimeLedger — Software Requirements Specification

## 1. Introduction

UptimeLedger is a serverless monitoring and incident intelligence
platform for authorized websites and APIs.

Its purpose is to detect service failures, track incidents,
notify operators and produce reliability reports.

## 2. Development Methodology

Agile SDLC with continuous Software Quality Assurance.

## 3. Milestone 1 Scope

Milestone 1 implements a Python HTTP monitoring engine.

All monitoring will be performed against an explicitly
controlled local test service.

AWS resources are not required.

## 4. Functional Requirements

### FR-M1-01 — HTTP Monitoring

The application shall send an HTTP request to an approved
service running on 127.0.0.1.

### FR-M1-02 — Response Measurement

The application shall record:
- HTTP status code
- Response latency in milliseconds
- UTC timestamp
- Monitor identifier

### FR-M1-03 — Health Classification

The application shall classify HTTP 2xx responses as healthy.

All other HTTP response status classes shall be classified
as unhealthy during Milestone 1.

### FR-M1-04 — Error Handling

The application shall handle:
- HTTP error responses
- Connection failures
- Request timeouts

Network failures shall not crash the monitoring process.

### FR-M1-05 — JSON Output

The application shall generate structured JSON results
through a command-line interface.

### FR-M1-06 — URL Restrictions

The application shall reject unauthorized, malformed
and non-loopback monitoring URLs.

## 5. Nonfunctional Requirements

### NFR-M1-01 — Offline Testing

Unit tests shall run without Internet access.

### NFR-M1-02 — Code Quality

All source code shall pass Ruff linting and formatting checks.

### NFR-M1-03 — Reproducibility

Python dependencies shall be managed through uv.

The project shall include pyproject.toml and uv.lock.

### NFR-M1-04 — Security and Cost

No AWS infrastructure shall be created for this milestone.

Credentials must not be committed to the repository.

## 6. Out of Scope

The following will be implemented in later milestones:

- AWS Lambda
- DynamoDB
- EventBridge
- SQS
- SNS
- S3
- Incident state machine
- Automated outage notifications
- Historical reporting

## 7. Acceptance Criteria

Milestone 1 is accepted when the HTTP checker correctly
handles successful responses, failures, timeouts and
invalid inputs.

Automated tests, local demonstrations and code-quality
checks must pass.
