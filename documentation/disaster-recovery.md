# Disaster Recovery and Reliability

## Application Recovery

- Application Load Balancer health checks.
- Auto Scaling instance replacement.
- Versioned Golden AMIs.
- Launch Template version management.
- Instance Refresh deployment strategy.

## Database Recovery

- Multi-AZ RDS architecture design.
- Automated database backups.
- Seven-day backup retention design.
- Manual database snapshots.
- Snapshot restoration.
- Point-in-time recovery.

## Recovery Objectives

| Scenario | Target RPO | Target RTO |
|---|---|---|
| Application instance failure | 0 | 10 minutes |
| Multi-AZ database failover | Near zero | 5 minutes |
| Manual snapshot recovery | Snapshot dependent | 60 minutes |
| Point-in-time recovery | 5 minutes | 60 minutes |

These values are proposed design objectives,
not measured recovery results or AWS guarantees.

## Recovery Exercises

- Application instance failure.
- NGINX service failure.
- Auto Scaling instance replacement.
- Database failover.
- Manual snapshot restoration.
- Point-in-time database recovery.

## Recovery Validation

- Application health endpoint.
- Database readiness endpoint.
- Employee API availability.
- Database record verification.
- Application CRUD operations.
- CloudWatch metrics and logs.
