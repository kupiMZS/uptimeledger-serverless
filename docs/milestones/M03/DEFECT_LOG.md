# M03 — Defect and Corrective Action Log

## M03-IAM-001 — Read-Only Audit Permission Denial

| Field | Recorded finding |
|---|---|
| Category | IAM configuration / predeployment audit |
| Severity | Blocking for resource-name verification |
| Detection | Initial read-only AWS audit |
| Affected operations | `events:DescribeEventBus`, `dynamodb:DescribeTable` |
| Initial behavior | AccessDeniedException |
| Corrective action | Scoped inline read policy |
| Policy name | `UptimeLedgerM03ReadOnlyAudit` |
| Retest | ResourceNotFoundException for both services |
| Final inventory | Five NOT_FOUND results |
| Read-only defect status | Resolved |
| Deployment authorization | Not granted |

The AccessDenied results showed that effective read
permissions were insufficient at the initial audit.

After the inline policy was added, both operations
proceeded to resource lookup. This supports successful
correction of the scoped read-permission issue.

Further review of the existing broad IAM policies,
deployment permissions, budget controls and live
infrastructure security remains open.

Evidence:
- [Verified audit JSON](evidence/predeployment-resource-audit-verified.json)
- [Screenshot gallery](EVIDENCE_GALLERY.md)
