# M04 — Security Review

## 1. Identity and permissions

The Lambda execution role is created by the M04 template and trusts `lambda.amazonaws.com`.

Its inline policy is limited to:
- `sqs:ReceiveMessage`, `sqs:DeleteMessage`, and `sqs:GetQueueAttributes` on the processing queue.
- `dynamodb:GetItem` and `dynamodb:PutItem` on the monitor-state table.
- `logs:CreateLogStream` and `logs:PutLogEvents` on the processor log group.

The EventBridge queue policy grants `sqs:SendMessage` to `events.amazonaws.com` and conditions each statement on the ARN of the M04 routing rule.

The event publisher's `events:PutEvents` permission is not defined by this template. It must be separately scoped to the intended bus.

## 2. Data protection

- All three SQS queues explicitly enable SQS-managed server-side encryption using `SqsManagedSseEnabled: true`. No SSE-KMS or customer-managed encryption key is configured.
- DynamoDB encrypts table data at rest by default using an AWS-owned key. No AWS-managed or customer-managed KMS key is explicitly specified in the template.
- No secrets or static AWS credentials are embedded in the Lambda configuration.
- The Lambda uses its execution role for AWS access.

## 3. Runtime and resource limits

- Lambda timeout: 30 seconds.
- Lambda memory: 256 MB.
- Reserved concurrency: 2.
- SQS event-source maximum concurrency: 2.
- Queue visibility timeout: 180 seconds.
- Processing batch size: 5.
- Processor log retention: 7 days.

## 4. Data lifecycle risks

The table has point-in-time recovery disabled and deletion protection disabled. Stack-managed resources use `DeletionPolicy: Delete` and `UpdateReplacePolicy: Delete`.

Consequences:
- Deleting the stack deletes the monitor-state table and its data.
- Deleting the stack removes queued and dead-letter messages.
- This configuration is suitable only for a disposable development/test environment unless a separate retention and recovery design is approved.

## 5. Remaining security work

- Review the publisher identity and `events:PutEvents` permissions.
- Protect the external artifact bucket and restrict access to the exact artifact object.
- Consider artifact signing and provenance for a production release.
- Add alarms/alerts for queue age, DLQ depth, Lambda errors, and throttling before production use.
- Define backup, recovery, retention, and deletion-protection requirements before production use.
- Review the deployment role and CloudFormation execution role separately; they are not the Lambda runtime role.

## 6. Conclusion

The template uses a narrow runtime role and rule-scoped queue policy. The current configuration is disposable and does not constitute a complete production security or recovery posture.

## 7. Permissions Boundary and Deployment Separation

The M04 processor role now requires a dedicated
customer-managed permissions boundary containing
the same seven permitted runtime actions.

Thirteen local IAM policy drafts define the proposed
trust, caller, infrastructure execution, inspection,
publisher and artifact-access permissions.

Change-set creation, execution, event publication,
artifact upload and teardown remain separately
authorized operations.

Nine static IAM security regression tests passed.
The full regression suite passed 159/159.

Effective AWS permissions, authorization conditions,
provider operations and live role assumptions remain
subject to further verification.
