# Security Architecture

## Network Security

- Three-tier VPC segmentation.
- Private application subnets.
- Isolated database subnets.
- Security group-based traffic restrictions.
- No public SSH access.
- Restricted client access to the load balancer.

## Identity and Access Management

- EC2 instance profile authentication.
- Temporary AWS credentials.
- Application-specific Secrets Manager access.
- Separate database administrator credentials.
- IMDSv2 enforcement.

## Encryption

- HTTPS between clients and the load balancer.
- TLS-verified PostgreSQL connections.
- Encrypted EBS volumes.
- Encrypted RDS storage and snapshots.

## Operating System Security

- Non-root application execution.
- Systemd service hardening.
- Restricted application file permissions.
- NGINX security headers.
- Session Manager administration.

## Known Security Limitations

- Application authentication is not implemented.
- Role-based access control is not implemented.
- Internal ALB-to-NGINX traffic uses HTTP.
- Automatic database secret rotation is disabled.
- AWS WAF is not configured.
- Comprehensive vulnerability scanning is pending.

This environment is intended for educational purposes
and uses synthetic employee records only.
