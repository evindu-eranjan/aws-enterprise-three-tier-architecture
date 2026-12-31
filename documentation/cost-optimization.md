# AWS Cost Optimization

## Cost Optimization Strategies

- Small EC2 instance types.
- Small RDS instance classes.
- GP3 storage volumes.
- Single NAT Gateway for laboratory use.
- Controlled Auto Scaling capacity.
- Limited CloudWatch log retention.
- Removal of temporary test instances.
- Removal of temporary database recovery instances.

## Main Cost Contributors

- EC2 instances.
- RDS Multi-AZ database.
- NAT Gateway.
- Application Load Balancer.
- Public IPv4 addresses.
- EBS volumes and snapshots.
- CloudWatch metrics and logs.
- Secrets Manager.
- Route 53 hosted zone.

## Cost Monitoring

- AWS Billing and Cost Management.
- AWS Cost Explorer.
- AWS Budgets.
- Resource tagging.

## Architecture Trade-offs

A single NAT Gateway reduces laboratory costs but
introduces a dependency on one Availability Zone.

Production environments should evaluate availability,
performance and cost requirements before selecting
a network architecture.

## Resource Lifecycle

Temporary resources should be removed after testing.

All unnecessary billable resources should be deleted
after completing the project.

Actual costs depend on the AWS Region, resource
configuration, usage duration and data transfer.
