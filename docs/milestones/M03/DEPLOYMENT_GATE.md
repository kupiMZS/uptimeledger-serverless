# M03 — AWS Deployment Authorization Gate

> **Status:** BLOCKED — not yet approved

## 1. Purpose

Prevent accidental infrastructure creation,
unexpected resource costs or misconfigured access.

Passing offline tests does not authorize deployment.

## 2. Predeployment Checklist

- [ ] Template implemented and locally validated
- [ ] Resource inventory matches M03 scope
- [ ] No unauthorized Lambda, schedule or event rule
- [ ] IAM/security findings reviewed
- [ ] Account identity verified
- [ ] Intended AWS Region verified
- [ ] Current pricing and credit status reviewed
- [ ] Budget alerts and billing visibility reviewed
- [ ] Stack name and resource tags documented
- [ ] Estimated usage and duration recorded
- [ ] Teardown and residual-check plan reviewed
- [ ] User explicitly authorizes the live deployment

## 3. Current Decision

**NO DEPLOYMENT AUTHORIZED.**

Only local source changes, tests and documentation
may proceed at this stage.

## 4. Required Cloud Evidence

If authorization is granted, record:

- Predeployment AWS identity and Region
- Reviewed CloudFormation changeset
- Final stack ID and status
- Physical resource identifiers
- Security settings
- Deployment errors and corrections
- Teardown command and final stack status
- Post-teardown residual-resource inventory
- Observed billing data, when available

## 5. Prohibited Shortcuts

Do not assume that an existing credit balance,
a successful AWS CLI login or passing local tests
constitutes authorization to create resources.

Do not describe costs as zero without billing evidence.
