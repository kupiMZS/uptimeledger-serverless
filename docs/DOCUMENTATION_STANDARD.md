# UptimeLedger — Documentation Standard

> Engineering documentation guidelines for the
> UptimeLedger project.

## 1. Why We Document

Documentation must help someone:

1. Understand the problem.
2. Learn the necessary technical concepts.
3. Understand the architecture.
4. Reproduce the implementation.
5. Review testing and quality evidence.
6. Identify limitations and risks.
7. Operate and troubleshoot the system.

Documentation should be accurate, readable, visual,
and traceable to actual engineering work.

## 2. Documentation Organization

~~~mermaid
flowchart TD
    A["Project README"] --> B["Documentation Hub"]
    B --> C["Project-wide Engineering"]
    B --> D["Milestone Library"]
    C --> E["Charter, SRS, RTM, Architecture, SQA"]
    D --> F["M00, M01, M02 ... M09"]
    F --> G["Overview, Design, Learning, Testing, Evidence"]
~~~

## 3. Ownership of Information

| File | Responsibility |
|---|---|
| Root README.md | Project introduction and quick start |
| docs/README.md | Documentation navigation |
| PROJECT_CHARTER.md | Project purpose, scope, stakeholders, risks |
| requirements/SRS.md | System requirements |
| requirements/RTM.md | Requirements linked to implementation and tests |
| architecture/ | System-wide architecture |
| sqa/ | Testing strategy and quality standards |
| ADR/ | Important architectural decisions |
| milestones/README.md | Milestone status index |

## 4. Individual Milestones

Every milestone has a README.md.

The README summarizes:

- Purpose and scope
- Status and deliverables
- Technical achievements
- Verification summary
- Links to detailed documents
- Outstanding limitations

It does not reproduce all implementation details.

## 5. Detailed Milestone Documents

| Document | When it is needed |
|---|---|
| LEARNING_GUIDE.md | Concepts, examples, diagrams, explanations |
| DESIGN.md | Architecture, algorithms, models, interfaces |
| IMPLEMENTATION.md | Source code structure and design reasoning |
| TEST_PLAN.md | Planned test scenarios and acceptance criteria |
| TEST_REPORT.md | Actual execution and verification outcomes |
| DEFECT_LOG.md | Problems, causes, fixes and retesting |
| SECURITY_REVIEW.md | Relevant threats and controls |
| COST_REVIEW.md | Cloud spending, resources and teardown |
| COMPLETION_REPORT.md | Final technical and quality assessment |
| evidence/ | Real terminal, test, deployment and audit outputs |

Documents should be separated when they have enough
distinct content to justify a standalone file.

Not every milestone needs every document.

## 6. Special Case: Milestone 0

M00 is the project initiation phase.

Its documentation consists primarily of:

- Project charter
- Initiation README
- Initiation report
- Repository evidence
- Links to project-wide requirements and SQA

Application implementation and test reports belong
to the appropriate implementation milestones.

## 7. SDLC Documentation Flow

~~~mermaid
flowchart LR
    A["Requirements"] --> B["Design"]
    B --> C["Implementation"]
    C --> D["Verification"]
    D --> E["Review"]
    E --> F["Closeout"]
~~~

Documentation is updated throughout the milestone,
not written only after coding is finished.

## 8. STLC Documentation Flow

~~~mermaid
flowchart TD
    A["Requirements Analysis"] --> B["Test Planning"]
    B --> C["Test Case Design"]
    C --> D["Environment Setup"]
    D --> E["Test Execution"]
    E --> F["Defect Tracking and Retesting"]
    F --> G["Test Closure"]
~~~

Test cases must be traceable to requirements.

Expected test behavior and actual execution results
must be distinguished.

## 9. Markdown Style Guidelines

- Use one clear H1 title per document.
- Begin with purpose and scope.
- Use descriptive section headings.
- Prefer concise paragraphs and meaningful tables.
- Use Mermaid diagrams when they explain behavior.
- Explain diagrams in ordinary language.
- Provide copy-pastable Linux commands.
- Link to source files and supporting documents.
- Define technical terms when first introduced.
- Distinguish current functionality from future plans.
- Record actual results rather than invented evidence.

## 10. Milestone Completion Policy

A milestone is completed when:

1. Scope and requirements are documented.
2. Relevant designs are available.
3. Implementation meets acceptance criteria.
4. Appropriate tests pass.
5. SQA evidence is recorded.
6. Relevant risks and limitations are documented.
7. Completion decisions are justified.
8. Pull-request review and merge are complete.
9. Documentation status reflects the final outcome.

No documentation file alone proves operational readiness.

## 11. Source of Truth

- Git history proves committed changes.
- The SRS defines approved requirements.
- The RTM links requirements to verification.
- Test output records observed execution.
- The completion report records acceptance decisions.
- The milestone README summarizes current status.

Where information changes, update the authoritative
document and link to it instead of duplicating it.

## 12. Review Policy

Documentation changes must undergo the same Git
branch and pull-request workflow as application code.

Markdown links and Mermaid rendering should be
reviewed before the pull request is merged.
