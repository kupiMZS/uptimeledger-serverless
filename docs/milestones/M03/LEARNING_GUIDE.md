# M03 — Learning AWS Infrastructure as Code

> **Status:** Conceptual learning guide
>
> **Cloud deployment:** Not performed

## 1. What Is Infrastructure as Code?

Infrastructure as Code, or IaC, means describing
cloud resources using version-controlled definitions.

Instead of manually creating everything through
the AWS Console, a template describes the
resources that should exist.

## 2. What Is CloudFormation?

AWS CloudFormation is an IaC service.

A template is a file describing resources.

A stack is the managed deployment of that template.

~~~mermaid
flowchart TD
    A["YAML Template"] --> B["CloudFormation Stack"]
    B --> C["Resources"]
    C --> D["Events Bus, SQS, DynamoDB"]
~~~

Writing a template locally does not deploy a stack.

## 3. What Is EventBridge?

EventBridge routes events according to configured rules.

M03 proposes creating a custom event bus.

Actual event-routing rules will be implemented later.

## 4. What Is SQS?

Amazon SQS is a managed message queue.

It helps separate a message producer from a consumer.

A consumer can receive messages and process them
independently of the event producer.

## 5. What Is a Dead-letter Queue?

A dead-letter queue can hold messages that
could not be processed successfully.

This helps engineers investigate repeated failures.

It is not a substitute for application monitoring
or complete failure-recovery design.

## 6. What Is DynamoDB?

DynamoDB is a managed NoSQL database.

M03 proposes a state table keyed by monitor_id.

M04 will design how the incident engine's state
is serialized, updated and protected from races.

## 7. What Is IAM?

IAM controls who or what can access AWS resources.

Least privilege means granting only required actions
against only required resources.

Never place access keys or secrets in Git.

## 8. What Is an AWS Region?

An AWS Region identifies the geographic AWS
location in which regional services are deployed.

The account and Region must be verified before
running a deployment command.

## 9. What Does Teardown Mean?

Teardown means deleting the sandbox resources
when the demonstration is over.

Deleting a CloudFormation stack does not always
guarantee that every resource has disappeared.

Deletion policies and resource inventory must
be reviewed after teardown.

## 10. Useful Interview Questions

### Why use CloudFormation?

It makes infrastructure definitions reviewable,
repeatable and version controlled.

### Why use an SQS DLQ?

It separates failed messages for later investigation.

### Why use DynamoDB on-demand mode?

It avoids selecting fixed provisioned read/write
capacity for this small initial design.

It does not mean usage will always be free.

### Why separate M03 and M04?

M03 establishes resources.

M04 implements routing and consumption behavior.

### Why validate before deploying?

Template mistakes, expensive resources and
unsafe permissions are cheaper to correct locally.

## 11. Learning Outcome

By the end of M03, the learning guide should include
the actual template, source walkthrough, validation
outputs, resource lifecycle and troubleshooting.

The actual implementation and verification are documented in IMPLEMENTATION.md and TEST_REPORT.md.
