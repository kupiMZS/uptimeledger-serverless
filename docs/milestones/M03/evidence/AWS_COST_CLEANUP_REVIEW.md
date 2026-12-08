# M03 AWS Cost Cleanup Review

Date: 2026-12-07
Region reviewed: ap-south-1 and us-west-2
Deployment status: NO DEPLOYMENT AUTHORIZED

## Investigation Summary

AWS Cost Explorer and Cost Anomaly Detection were
reviewed for unexpected infrastructure charges.

Prior inventory confirmed:
- No running EC2 instances in the two reviewed regions
- Two stopped EC2 instances in Mumbai
- 38 GiB of provisioned gp3 EBS storage in Mumbai
- No account-owned EBS snapshots in either region
- An active, unused Application Load Balancer in Mumbai

## Unused ALB Cleanup

Resource: ubuntu-machine-group-1
Region: ap-south-1
Type: Application Load Balancer

Pre-deletion findings:
- Load balancer was active
- Deletion protection was disabled
- HTTP listener on port 80
- Listener action: forward
- No registered target instances
- User confirmed the load balancer was no longer needed

Post-deletion verification:
- ALB lookup: []
- Previous public IP allocation lookup: []
- Previous network interface lookup: []
- Original target group: still present

Result: PASS - Old ALB and associated networking
resources were no longer returned by AWS inventory.

## Remaining Cost Considerations

- 38 GiB of EBS volumes remain provisioned
- Two stopped EC2 instances remain available
- Historical billing data may continue showing past costs
- AWS budgets are alerts, not spending hard limits
- AWS credits do not guarantee zero future charges
- Other AWS regions/services were not exhaustively audited

## Project Safety

- Cleanup concerned infrastructure outside M03
- No M03 CloudFormation deployment performed
- No M03 IAM policies modified
- No M03 infrastructure resources created
- Existing untracked files preserved

## Outstanding M03 Gates

- Finalize rollback and failure-recovery procedure
- Revalidate IAM and CloudFormation permissions
- Complete predeployment tests and cost review
- Record explicit deployment authorization
- Perform authorized deployment and teardown
- Complete M03 acceptance criteria

**NO DEPLOYMENT AUTHORIZED.**
