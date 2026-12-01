# UptimeLedger — Project Charter

> **Project:** Serverless API Monitoring & Incident Intelligence
>
> **Development approach:** Incremental SDLC with continuous SQA
>
> **Initiation phase:** Milestone 0
>
> **Status:** Initiation baseline documented; retrospective charter merged in PR #3

---

## 1. Executive Summary

UptimeLedger is a learning-driven cloud engineering project
designed to monitor authorized APIs, identify sustained
service outages, track recovery, and produce reliability reports.

The project also demonstrates software engineering
principles through documented requirements, architecture,
testing, security, deployment, and operational practices.

## 2. Problem Statement

Small engineering teams may operate important services
without a dedicated reliability monitoring platform.

An individual HTTP request can detect a failure, but it
cannot independently determine whether an outage is
sustained, maintain incident history, or produce reports.

UptimeLedger aims to address these limitations through
an event-driven serverless architecture.

## 3. Project Objectives

1. Monitor a small set of authorized API endpoints.
2. Record HTTP status, latency, errors, and timestamps.
3. Distinguish temporary failures from confirmed outages.
4. Track incident opening and recovery.
5. Provide outage and recovery notifications.
6. Generate reliability reports.
7. Demonstrate safe event processing and recovery.
8. Provision infrastructure reproducibly.
9. Apply SDLC, STLC, SQA, and DevOps practices.
10. Keep AWS cost exposure controlled and documented.

## 4. Intended Users and Stakeholders

| Stakeholder | Interest |
|---|---|
| Service operator | Understand service health |
| Developer | Investigate API failures |
| DevOps engineer | Operate monitoring infrastructure |
| Project maintainer | Maintain code, tests, and documentation |
| Technical reviewer | Evaluate engineering quality and evidence |

These are intended user roles, not a claim of
existing production customers.

## 5. High-Level System Concept

~~~mermaid
flowchart LR
    A["Approved APIs"] --> B["Health Monitoring"]
    B --> C["Incident Intelligence"]
    C --> D["Notifications"]
    C --> E["Reliability History"]
    E --> F["Reports"]
~~~

This diagram represents the project concept.
The complete architecture will be built incrementally.

## 6. Planned Technology Stack

| Category | Technology |
|---|---|
| Language | Python |
| Dependency management | uv |
| HTTP client | HTTPX |
| Testing | pytest |
| Code quality | Ruff |
| Source control | Git and GitHub |
| Compute | AWS Lambda |
| Scheduling | EventBridge Scheduler |
| Event routing | EventBridge |
| Messaging | Amazon SQS |
| Database | DynamoDB |
| Notifications | Amazon SNS |
| Reporting storage | Amazon S3 |
| Observability | Amazon CloudWatch |
| Infrastructure as Code | CloudFormation |
| CI/CD | GitHub Actions |

AWS components are planned for later milestones.

## 7. Scope

### MVP scope

- One to three authorized HTTPS endpoints
- Scheduled health checks
- Structured monitoring observations
- Incident confirmation and recovery rules
- Durable event processing
- Outage and recovery notifications
- JSON and CSV reports
- Monitoring logs and failure diagnostics
- Automated testing
- Reproducible deployment and teardown

### Out of scope

- Arbitrary third-party endpoint scanning
- Large public monitoring dashboard
- Multi-region monitoring in the initial MVP
- Commercial SLA guarantees
- Automatic application self-healing
- Large-scale infrastructure orchestration

## 8. Development Methodology

UptimeLedger uses incremental, milestone-oriented SDLC
with requirements-to-test traceability.

~~~mermaid
flowchart TD
    A["Requirements"] --> B["Design"]
    B --> C["Implementation"]
    C --> D["Testing"]
    D --> E["Review"]
    E --> F["Milestone Acceptance"]
    F --> G["Next Increment"]
    D -->|"Failed checks"| C
~~~

Each milestone includes appropriate STLC and SQA
activities rather than postponing testing until the end.

## 9. Project Lifecycle and Cost Policy

| Mode | Meaning |
|---|---|
| LOCAL | Development without AWS resources |
| DEMO | Controlled AWS deployment |
| PAUSED | Scheduled activity disabled; resources may remain |
| DESTROYED | Sandbox removed and residual resources checked |

PAUSED is not guaranteed to have zero cost.

An AWS Budget alert is not a spending limit.

## 10. Initial Risk Assessment

| Risk | Mitigation |
|---|---|
| Unexpected AWS charges | Local-first work, budgets, teardown |
| Unauthorized endpoint access | Strict authorization and allowlists |
| False incident alerts | Failure confirmation thresholds |
| Duplicate events | Idempotent event processing |
| Lost processing events | Queues, retries, dead-letter queues |
| Excessive IAM permissions | Least-privilege roles |
| Secrets in GitHub | No committed credentials |
| Incomplete testing | Requirement-based SQA evidence |
| Documentation becoming outdated | Milestone review and closeout |

## 11. Success Criteria

Project success requires verified evidence that:

- Core requirements have been implemented.
- Relevant automated tests pass.
- Incident behavior works under controlled failures.
- Cloud resources can be reproducibly deployed.
- Operational failures can be investigated.
- Teardown and residual-resource checks succeed.
- Documentation reflects the real implementation.

These are planned project-level acceptance criteria,
not claims that all outcomes have been achieved.

## 12. Milestone Roadmap

See [Milestone Documentation](milestones/README.md).

## 13. Project Constraints

- Learn the underlying engineering concepts.
- Use Ubuntu CLI for development workflows.
- Prefer local testing before AWS deployment.
- Keep cloud infrastructure low-cost and disposable.
- Avoid claiming unverified reliability or security.

## 14. Initial Approval Decision

The project scope and incremental implementation
approach were established, and repository work began.

Implementation progress and verified results are
documented separately in milestone completion reports.
