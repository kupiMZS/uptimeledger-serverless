# M04 Artifact Storage Plan

## Document Control

| Field | Value |
|---|---|
| Date | 2026-12-26 |
| Status | DRAFT |
| Region | ap-south-1 |
| Authorization | NO-GO |

## Proposed Bucket

    uptimeledger-m04-artifacts-ACCOUNT_ID-ap-south-1

The bucket name remains subject to availability,
ownership and configuration verification.

Required settings:

- Block all public access.
- Bucket owner enforced object ownership.
- SSE-S3 encryption.
- Unversioned disposable artifact storage.
- No public bucket policy.
- No unrelated objects.

## Approved Artifact Candidate

Filename:

    uptimeledger-m04-processor.zip

SHA-256:

    ad9f3798c420058727c4b77e5f60fc7aef5a245a8242e54af84a2baf4158a2fb

Object key:

    m04/ad9f3798c420058727c4b77e5f60fc7aef5a245a8242e54af84a2baf4158a2fb/uptimeledger-m04-processor.zip

Compressed size: 18758329 bytes.

## Permission Separation

- Artifact inspection: read-only.
- Artifact upload: separately approved conditional PUT.
- CloudFormation execution: read-only access to the ZIP.
- Artifact cleanup: separately approved exact-object deletion.

The upload must use SSE-S3 and If-None-Match: *.

## Lifecycle

1. Review account and bucket availability.
2. Obtain separate bucket creation authorization.
3. Verify bucket ownership and security settings.
4. Reverify local artifact SHA-256.
5. Obtain separate upload authorization.
6. Upload and independently verify the object checksum.
7. Use the approved bucket and key in the change set.
8. Complete the authorized infrastructure lifecycle.
9. Obtain separate artifact cleanup authorization.
10. Verify artifact removal.
11. Separately authorize deletion of the empty
    dedicated bucket, if applicable.

Bucket deletion is not granted by the artifact
object-cleanup policy.

No bucket or artifact has been created or uploaded.

**NO M04 DEPLOYMENT AUTHORIZED.**
