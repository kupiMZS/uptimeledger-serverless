# M00 — Project Initiation Report

## 1. Purpose

Record the project initiation activities and
the actual engineering foundation established
before UptimeLedger's first application milestone.

## 2. Project Identification

**Name:** UptimeLedger

**Repository:**
https://github.com/kupiMZS/uptimeledger-serverless

**Category:** Cloud Engineering / DevOps / Serverless

## 3. Environment Setup

The initial local development environment included:

- Ubuntu Linux
- Python 3.15
- uv
- Git
- GitHub CLI
- pytest
- Ruff
- HTTPX

Python dependencies are defined using pyproject.toml
and locked through uv.lock.

## 4. Repository Initialization

The repository was initialized with Git and published
on GitHub.

Initial commit:

`527f3cd — chore: initialize UptimeLedger with uv and SQA`

The documentation framework was subsequently added
through a feature branch and merged via PR #1.

Merge commit:

`6da23ca`

## 5. Documentation Foundation

The initial documentation framework established:

- Milestone directories M00 through M09
- Initial Software Requirements Specification
- Requirements Traceability Matrix
- Software Quality Assurance Test Plan
- Milestone completion report template
- Evidence directory structure
- Automated M01 evidence collection script

## 6. Engineering Decisions

| Decision | Rationale |
|---|---|
| Python | Suitable for AWS Lambda and testing |
| uv | Reproducible dependency management |
| pytest | Automated functional verification |
| Ruff | Consistent code quality |
| Git feature branches | Isolate changes for review |
| GitHub pull requests | Review before integration |
| Local-first development | Control AWS costs |
| Milestone documentation | Preserve engineering history |

## 7. SDLC and STLC Foundation

The initial process adopts:

- Incremental requirements development
- Design before implementation
- Test planning linked to requirements
- Automated verification
- Defect documentation
- Pull-request review
- Milestone acceptance gates

The testing framework was subsequently exercised
during M01. Those test outcomes belong to M01,
not to this initiation report.

## 8. Initial Risks

The project identified key areas requiring control:

- AWS spending
- Endpoint authorization
- IAM permissions
- Duplicate and missing events
- False alerts
- Operational recovery
- Test coverage
- Documentation maintenance

See the project charter for the initial risk table.

## 9. Verification Evidence

| Item | Evidence | Assessment |
|---|---|---|
| Repository creation | Initial Git commit 527f3cd | Verified |
| Documentation structure | PR #1, merge 6da23ca | Verified |
| Requirements baseline | docs/requirements/SRS.md | Available |
| Traceability framework | docs/requirements/RTM.md | Available |
| Testing framework | docs/sqa/TEST_PLAN.md | Available |
| Project charter | docs/PROJECT_CHARTER.md | Added retrospectively |
| AWS account resource audit | Not conducted in M00 | Not verified |

## 10. Gaps Found During Retrospective Review

The original M00 README contained placeholder text.

A formal project charter was also missing from the
tracked documentation baseline.

These gaps are being corrected without altering
the historical implementation or test evidence.

## 11. Lessons Learned

Project initiation needs its own documentation,
even when the initial setup feels straightforward.

Requirements, testing strategy, repository conventions,
security boundaries and cloud-cost constraints should
be established early.

## 12. Acceptance Matrix (Retrospective)

The following maps original initiation objectives to repository artifacts.
"Verified" means repository evidence was inspected; "documented" does
not imply that independent environment or AWS audits were performed.

| Initiation objective | Deliverable / evidence | Assessment |
|---|---|---|
| Establish repository | [Initial commit `527f3cd`](https://github.com/kupiMZS/uptimeledger-serverless/commit/527f3cd) | Verified |
| Establish documentation workflow | [Merged PR #1](https://github.com/kupiMZS/uptimeledger-serverless/pull/1) | Verified |
| Define purpose and scope | [Project charter](../../PROJECT_CHARTER.md) | Documented retrospectively |
| Record initial requirements | [SRS](../../requirements/SRS.md) | Available |
| Plan software testing | [SQA test plan](../../sqa/TEST_PLAN.md) | Available |
| Establish requirements traceability | [RTM](../../requirements/RTM.md) | Available |
| Define project roadmap | [Milestone index](../README.md) | Available |
| Establish Python tooling | `pyproject.toml` and `uv.lock` in repository | Configuration verified; no historical clean-machine test |
| Record risks and controls | Project charter, Sections 9–10 | Documented |
| Document retrospective initiation history | [PR #3](https://github.com/kupiMZS/uptimeledger-serverless/pull/3) | Merged |

**Not performed in M00:** AWS resource/billing audit, formal vulnerability
assessment, clean-environment reproducibility certification, or production
monitoring. These are not M00 acceptance requirements and are not claimed.

## 13. Completion Decision

Initiation activities: Supported by repository history.

Retrospective documentation: Merged in PR #3 (`9f4748d`).

Final M00 documentation closure: Completed retrospectively;
verified Git evidence preserved and limitations disclosed.

No AWS resource inventory or billing verification
is claimed for this milestone.
