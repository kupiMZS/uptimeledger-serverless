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

---

## 8. Milestone 2 Requirements

### 8.1 Scope

M02 introduces a deterministic incident-state engine
using observations from the M01 monitoring component.

All implementation and verification remain local.

### 8.2 Functional Requirements

#### FR-M2-01 — Observation Contract

The system shall represent each observation using
a monitor ID, event ID, sequence number, UTC timestamp,
health status, HTTP status, latency and error type.

The required values shall be validated before
the observation modifies incident state.

#### FR-M2-02 — Incident State Representation

The system shall represent incident status using:

- UP
- SUSPECT
- DOWN
- RECOVERING

It shall maintain counters and active incident identity.

#### FR-M2-03 — Failure Confirmation

The first consecutive unhealthy observation shall
transition UP to SUSPECT.

The second consecutive failure shall remain SUSPECT.

The third consecutive failure shall transition to DOWN
and generate exactly one incident-open signal.

#### FR-M2-04 — Recovery Confirmation

A successful observation during SUSPECT shall return UP.

The first successful observation during DOWN shall
transition to RECOVERING.

The second consecutive success shall return UP
and generate exactly one resolution signal.

#### FR-M2-05 — Recovery Interruption

A new failure during RECOVERING shall return the
monitor to DOWN without opening another incident.

The active incident identifier shall be preserved.

#### FR-M2-06 — Duplicate Event Protection

Reprocessing the most recently accepted observation
with identical sequence and event identity shall
leave the state unchanged and emit no new signal.

#### FR-M2-07 — Ordering and Gap Handling

A lower sequence number shall be treated as stale
without changing the incident state.

A repeated sequence with a conflicting event ID
shall be rejected.

A sequence gap shall be rejected for reconciliation
rather than incorrectly counting nonconsecutive checks.

#### FR-M2-08 — Monitor Isolation

An observation shall modify only the corresponding
monitor's incident state.

Monitor identity mismatches shall be rejected.

#### FR-M2-09 — Deterministic Transition Interface

Given the same valid prior state and observation,
the engine shall produce the same state and signals.

Core transitions shall not perform HTTP requests,
AWS API calls, file writes or network operations.

#### FR-M2-10 — M01 Integration Contract

The system shall define a local adapter from
M01 CheckResult to a versioned incident observation.

Event ID and sequence metadata shall be supplied
by the caller; they are not generated by M01.

### 8.3 Nonfunctional Requirements

#### NFR-M2-01 — Offline Testability

All M02 unit tests shall run without Internet
or AWS access.

#### NFR-M2-02 — Code Quality

The implementation shall pass pytest, Ruff lint
and Ruff formatting verification.

#### NFR-M2-03 — Idempotent Decision Semantics

Duplicate observations shall not cause duplicate
incident-open or incident-resolve signals within
the locally modeled state machine.

#### NFR-M2-04 — Data Validation

Invalid event identifiers, monitor identifiers,
sequences, timestamps and result values shall
be rejected with documented errors.

#### NFR-M2-05 — Security and Cost

The milestone shall not provision AWS infrastructure
or require cloud credentials.

#### NFR-M2-06 — Reproducibility

Tests and evidence collection shall use the
existing uv-managed project environment.

### 8.4 Explicit Exclusions

The following are not M02 deliverables:

- DynamoDB persistence
- SQS or EventBridge integration
- Actual SNS notifications
- Distributed locking or atomic database updates
- Production-grade event replay orchestration
- Scheduled monitoring
- Cloud deployment

### 8.5 Acceptance Criteria

M02 is accepted when defined transitions, counters,
deduplication, ordering checks and monitor isolation
pass automated tests.

Requirement-to-test traceability, test evidence,
defect review and documentation must be completed.

A merged pull request is required for final closeout.

---

## 9. Milestone 3 Requirements

### 9.1 Scope

M03 establishes a small AWS infrastructure foundation
using CloudFormation. Requirements and verification
begin locally before any approved live deployment.

### 9.2 Functional Requirements

#### FR-M3-01 — Infrastructure as Code

Define the M03 foundation in a version-controlled
CloudFormation template.

#### FR-M3-02 — Custom Event Bus

Define one custom EventBridge event bus for
future UptimeLedger observation events.

#### FR-M3-03 — Processing Queue

Define one SQS standard processing queue for
future asynchronous processing.

#### FR-M3-04 — Dead-letter Queue

Define a dedicated SQS dead-letter queue and
a redrive policy for processing failures.

#### FR-M3-05 — Incident State Storage

Define a DynamoDB state table with a monitor_id
String partition key and PAY_PER_REQUEST mode.

#### FR-M3-06 — Security Controls

Specify appropriate encryption, scope restrictions
and safe defaults for the planned resources.

#### FR-M3-07 — Parameters and Outputs

Provide configuration parameters and nonsensitive
outputs for future infrastructure integration.

#### FR-M3-08 — Resource Cleanup

Document and verify a repeatable teardown procedure.
Residual resources must be checked after deletion.

#### FR-M3-09 — Controlled Resource Scope

Do not include Lambda functions, schedules, event
routing rules or notification workloads in M03.

### 9.3 Nonfunctional Requirements

#### NFR-M3-01 — Deployment Authorization

No AWS resources shall be provisioned before the
deployment gate is satisfied and the live test is
explicitly authorized.

#### NFR-M3-02 — Offline Testability

Infrastructure definitions and constraints shall
be testable locally without AWS credentials.

#### NFR-M3-03 — Minimal Cost Exposure

The sandbox shall minimize idle resources,
recurring usage and unneeded billable features.

#### NFR-M3-04 — Credential Safety

Credentials shall not be embedded in source,
CloudFormation outputs or recorded evidence.

#### NFR-M3-05 — Reproducible Teardown

Deletion behavior and resource-retention limitations
shall be reviewed before deployment.

#### NFR-M3-06 — Regression Quality

The existing M01 and M02 test suite and Ruff checks
shall remain passing.

#### NFR-M3-07 — Traceable Evidence

Requirements, tests, actual results, security review,
cost observations and final acceptance shall
remain traceable in milestone documentation.

### 9.4 Acceptance

Offline implementation and validation are the
first stage of acceptance.

Full M03 infrastructure acceptance also requires
approved cloud deployment, actual resource
verification, teardown evidence and PR merge.

If a live deployment is not approved, full
cloud acceptance shall not be claimed.
