# 📚 UptimeLedger Documentation Hub

Welcome to the technical documentation for UptimeLedger.

This documentation is designed for three audiences:

1. Beginners learning Python, HTTP and AWS engineering
2. Developers reviewing implementation and design
3. Reviewers evaluating tests, quality and reliability

## 🧭 Documentation Map

~~~mermaid
flowchart TD
    A["Start Here"] --> B["Requirements"]
    A --> C["System Architecture"]
    A --> D["Software Quality"]
    A --> E["Milestones"]

    B --> F["SRS and RTM"]
    C --> G["Design and Data Flow"]
    D --> H["Test Plan and Evidence"]
    E --> I["Learning Guides"]
    E --> J["Implementation Reports"]
    E --> K["Completion Reports"]
~~~

## Start Here

- [Documentation Standard](DOCUMENTATION_STANDARD.md)
- [Project Charter](PROJECT_CHARTER.md)
- [M00 — Project Initiation](milestones/M00/README.md)
- [M01 — HTTP Monitoring](milestones/M01/README.md)
- [M02 — Incident Intelligence](milestones/M02/README.md)
- [M03 — AWS Core Infrastructure](milestones/M03/README.md)

## Requirements Engineering

- [Software Requirements Specification](requirements/SRS.md)
- [Requirements Traceability Matrix](requirements/RTM.md)

The SRS defines what the system must do.

The RTM links requirements to their implementation
and verification evidence.

## Architecture and Design

- [System Overview](architecture/SYSTEM_OVERVIEW.md)

Architecture documentation separates the components
already implemented from those planned for later milestones.

## Software Quality Assurance

- [SQA Test Plan](sqa/TEST_PLAN.md)

Testing covers unit behavior, integration behavior,
failure scenarios and acceptance criteria.

Actual results must always be recorded separately
from expected outcomes.

## Milestone Documentation

- [All Milestones](milestones/README.md)
- [M01 Learning Guide](milestones/M01/LEARNING_GUIDE.md)
- [M01 Implementation](milestones/M01/IMPLEMENTATION.md)
- [M01 Test Report](milestones/M01/TEST_REPORT.md)
- [M01 Defect Log](milestones/M01/DEFECT_LOG.md)
- [M01 Completion Report](milestones/M01/COMPLETION_REPORT.md)

## Documentation Principles

Every milestone should explain:

- What problem we are solving
- Why this feature is necessary
- How the architecture works
- How individual components interact
- Why important design decisions were made
- What tests were written
- What actually passed or failed
- What limitations remain
- What we learned
- How the milestone was reviewed

## Evidence Policy

We do not invent test results, screenshots,
cloud costs, deployment outcomes or coverage percentages.

Measurements come from actual executions.

Planned designs must be labeled as planned.


## M02 — Incident Intelligence (Completed)

- [Milestone Overview](milestones/M02/README.md)
- [Detailed Design](milestones/M02/DESIGN.md)
- [Learning Guide](milestones/M02/LEARNING_GUIDE.md)
- [STLC Test Plan](milestones/M02/TEST_PLAN.md)
- [M02 Implementation](milestones/M02/IMPLEMENTATION.md)
- [M02 Test Report](milestones/M02/TEST_REPORT.md)
- [M02 Defect Log](milestones/M02/DEFECT_LOG.md)
- [M02 Security Review](milestones/M02/SECURITY_REVIEW.md)
- [M02 Cost Review](milestones/M02/COST_REVIEW.md)
- [M02 Completion Report](milestones/M02/COMPLETION_REPORT.md)

M02 local implementation and verification are complete. PR #6 was merged as `7855e56`.

## M03 — AWS Core Infrastructure (Offline Verified)

- [Overview](milestones/M03/README.md)
- [Design](milestones/M03/DESIGN.md)
- [Learning Guide](milestones/M03/LEARNING_GUIDE.md)
- [STLC Test Plan](milestones/M03/TEST_PLAN.md)
- [Security Review](milestones/M03/SECURITY_REVIEW.md)
- [Cost Review](milestones/M03/COST_REVIEW.md)
- [Deployment Gate](milestones/M03/DEPLOYMENT_GATE.md)

- [Implementation](milestones/M03/IMPLEMENTATION.md)
- [Offline Test Report](milestones/M03/TEST_REPORT.md)

M03 has not deployed any AWS infrastructure.
