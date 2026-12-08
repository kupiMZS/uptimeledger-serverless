# M03 — STLC Test Plan

> **Status:** Offline and approved cloud lifecycle tests executed

## 1. Testing Objective

Verify that the proposed infrastructure template
matches the approved requirements, security
boundaries, cost policy and teardown criteria.

## 2. Testing Process

~~~mermaid
flowchart TD
    A["Review Requirements"] --> B["Create Test Cases"]
    B --> C["Implement Offline Tests"]
    C --> D["Execute and Record Evidence"]
    D --> E{"Deployment Gate Approved?"}
    E -->|No| F["Stop after local verification"]
    E -->|Yes| G["Controlled Cloud Validation"]
    G --> H["Teardown and Residual Audit"]
    H --> I["STLC Report and Closeout"]
~~~

## 3. Planned Offline Tests

| ID | Verification |
|---|---|
| TC-M3-01 | CloudFormation template parses and validates offline |
| TC-M3-02 | Only approved resource types exist |
| TC-M3-03 | Custom event bus is defined |
| TC-M3-04 | Main SQS queue is defined |
| TC-M3-05 | SQS dead-letter queue is defined |
| TC-M3-06 | Main queue references the correct DLQ |
| TC-M3-07 | Queue encryption is configured appropriately |
| TC-M3-08 | DynamoDB uses PAY_PER_REQUEST and monitor_id key |
| TC-M3-09 | Required outputs are present without secrets |
| TC-M3-10 | Environment and stack naming are safe |
| TC-M3-11 | No schedules, Lambda or live event rules are defined |
| TC-M3-12 | No public queue policies or wildcard IAM grants |
| TC-M3-13 | Disposable teardown policies are documented |
| TC-M3-14 | Required tags and parameters are validated |
| TC-M3-15 | No credentials or secrets are embedded |
| TC-M3-16 | Full regression, Ruff and repository checks pass |

## 4. Planned Cloud Tests — Gated

| ID | Verification |
|---|---|
| TC-M3-17 | Approved deployment uses confirmed account and Region |
| TC-M3-18 | Actual CloudFormation resources match approved inventory |
| TC-M3-19 | Stack deletion is performed and verified |
| TC-M3-20 | Residual resources and billing limitations are recorded |

The cloud tests are not authorized by this test plan.

## 5. Tools

Planned tools include:

- pytest
- Ruff
- Git
- uv
- Local CloudFormation template validator
- AWS CLI only after a deployment gate

Local template validation must not depend
on live AWS credentials.

## 6. Regression Protection

The M01 and M02 tests must continue to pass.

The last recorded main baseline had 81 passing
tests before M03 changes.

Fifteen M03 tests passed. See TEST_REPORT.md for recorded execution evidence.

## 7. Evidence Policy

Actual execution output will be saved under:

    docs/milestones/M03/evidence/

Test results, template validation, resources,
stack events and teardown must be recorded
from actual command results.

## 8. STLC Exit Criteria

Offline verification can close separately
from cloud deployment verification.

M03 as an infrastructure deployment milestone
cannot be declared fully completed without
its approved deployment and teardown evidence.

If cloud deployment is not approved, M03 must
remain in local validation or explicitly
adopt a revised milestone scope.

## Final Lifecycle Outcome

The approved M03 infrastructure was deployed,
inspected and removed on 2026-12-09.

All four resources reached CREATE_COMPLETE.
Live configuration verification passed 19/19 checks.
Teardown reached DELETE_COMPLETE and independent
residual-resource verification passed 5/5 checks.

Final local regression passed 96/96 tests.

Actual AWS charges remain unmeasured.

Earlier pending decisions and verification limitations
are preserved as historical records.

See [final live lifecycle evidence](evidence/LIVE_LIFECYCLE_VERIFICATION.md)
for results, timings and remaining limitations.

Technical acceptance passed. GitHub integration
remains pending.
