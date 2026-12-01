# 🛰️ UptimeLedger

### Serverless API Monitoring & Incident Intelligence Platform

**Detect failures. Track incidents. Prove reliability.**

> A learning-driven Cloud/DevOps engineering project developed
> through documented SDLC, STLC, SQA and Git-based reviews.

## 📌 Project Overview

UptimeLedger aims to help small engineering teams monitor
authorized websites and APIs, recognize sustained outages,
track recovery and generate reliability reports.

Rather than treating every failed HTTP request as a confirmed
incident, UptimeLedger will use an incident state machine
to distinguish temporary failures from sustained downtime.

## 🚦 Current Implementation

**M01 — Local HTTP Monitoring Engine: implemented and merged**

The current application supports:

- HTTP health checks against a controlled localhost server
- Response status classification
- Response latency measurements
- UTC observation timestamps
- Timeout and connection-error handling
- Structured JSON output
- Command-line execution
- Automated unit and integration tests

**Verified M01 evidence:**
25 automated tests passed and four live scenarios verified.

Cloud infrastructure, persistent incident tracking,
notifications and reporting are future milestones.

## 🏗️ Current Architecture

~~~mermaid
flowchart LR
    A["Ubuntu CLI"] --> B["Python HTTP Checker"]
    B --> C["Local Demo Server"]
    C --> D["CheckResult"]
    D --> E["JSON Output"]
    F["pytest"] -. "Unit and integration tests" .-> B
~~~

## 🧰 Technology Stack

| Area | Technologies |
|---|---|
| Language | Python 3.15 |
| Package management | uv |
| HTTP requests | HTTPX |
| Testing | pytest |
| Code quality | Ruff |
| Version control | Git and GitHub |
| Planned cloud infrastructure | AWS and CloudFormation |
| Planned CI/CD | GitHub Actions with OIDC |

## 🚀 Quick Start

Clone the repository:

~~~bash
git clone https://github.com/kupiMZS/uptimeledger-serverless.git
cd uptimeledger-serverless
uv sync --locked
~~~

Run tests:

~~~bash
uv run pytest -v
uv run ruff check .
uv run ruff format --check .
~~~

Run the automated local demonstration:

~~~bash
uv run python scripts/capture-m1-demo.py
~~~

This runs a temporary localhost HTTP server, verifies
the predefined scenarios and saves JSON evidence.

No AWS account is needed for these operations.

## 📚 Documentation

| Document | Description |
|---|---|
| [Documentation Hub](docs/README.md) | Central navigation |
| [Documentation Standard](docs/DOCUMENTATION_STANDARD.md) | File organization and engineering rules |
| [System Architecture](docs/architecture/SYSTEM_OVERVIEW.md) | Current and planned designs |
| [Software Requirements](docs/requirements/SRS.md) | Functional and nonfunctional requirements |
| [SQA Test Plan](docs/sqa/TEST_PLAN.md) | Verification approach |
| [Requirements Traceability](docs/requirements/RTM.md) | Requirements mapped to tests |
| [Milestone Library](docs/milestones/README.md) | Progress and milestone reports |
| [M01 Learning Guide](docs/milestones/M01/LEARNING_GUIDE.md) | Beginner-friendly technical explanations |
| [M01 Completion Report](docs/milestones/M01/COMPLETION_REPORT.md) | Verified results |

## 🔐 Security and Cost Strategy

- Local-first development
- Authorized monitoring endpoints only
- No AWS resources required during M01
- Infrastructure as Code for future deployment
- Planned pause, resume and teardown operations
- No long-lived AWS credentials in source control
- Cost tracking and cleanup verification

## ⚠️ Project Status

This repository is under active development.

The current local monitoring engine is not yet a
production-ready monitoring or alerting service.

Features described as planned must not be interpreted
as already deployed.

## 📄 Development Method

Incremental SDLC with requirements engineering,
design documentation, automated testing, SQA evidence,
feature branches and pull-request reviews.
