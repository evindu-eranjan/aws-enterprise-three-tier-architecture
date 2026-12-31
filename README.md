# Enterprise Three-Tier Architecture on AWS

A production-style, highly available, scalable and secure
HR Management Platform designed and deployed on AWS.

This project demonstrates cloud infrastructure engineering,
application deployment, network security, automated scaling,
centralized monitoring and disaster recovery.

## Architecture

![AWS Architecture](architecture/architecture.png)

## Project Objectives

- Design a secure three-tier AWS architecture.
- Deploy applications across multiple Availability Zones.
- Implement private application and database infrastructure.
- Configure automated scaling and instance replacement.
- Implement secure database credential management.
- Establish centralized monitoring and alerting.
- Practice backup, recovery and failure testing.
- Apply AWS Well-Architected Framework principles.

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon VPC | Network isolation |
| Amazon EC2 | Application hosting |
| Amazon RDS | PostgreSQL database |
| Elastic Load Balancing | Application traffic distribution |
| EC2 Auto Scaling | Scalability and self-healing |
| Amazon Route 53 | DNS management |
| AWS Certificate Manager | HTTPS certificates |
| AWS IAM | Identity and access management |
| AWS Secrets Manager | Database credential management |
| AWS Systems Manager | Secure private instance access |
| Amazon CloudWatch | Monitoring, metrics and logging |
| Amazon SNS | Operational notifications |
| Amazon EBS | Persistent instance storage |
| Amazon Machine Images | Immutable application deployment |
| NAT Gateway | Private outbound connectivity |
| Internet Gateway | Public network connectivity |
| Elastic IP | NAT Gateway public address |

## Technology Stack

| Component | Technology |
|---|---|
| Cloud Provider | AWS |
| Operating System | Amazon Linux 2023 |
| Backend | Python and FastAPI |
| Frontend | HTML, CSS and JavaScript |
| Reverse Proxy | NGINX |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Service Management | Systemd |
| Monitoring | CloudWatch Agent |
| Log Management | Logrotate |
| Version Control | Git and GitHub |

## Infrastructure Architecture

### Public Tier

- Internet-facing Application Load Balancer.
- Public subnets across two Availability Zones.
- HTTPS termination using AWS Certificate Manager.
- HTTP to HTTPS redirection.
- Restricted client access.

### Private Application Tier

- EC2 instances across two Availability Zones.
- Auto Scaling Group with minimum capacity of two.
- Maximum scaling capacity of four instances.
- CPU-based target tracking scaling policy.
- NGINX reverse proxy and FastAPI backend.
- Versioned Golden AMIs and Launch Templates.
- No public IP addresses.
- Administration through Session Manager.

### Isolated Database Tier

- Amazon RDS PostgreSQL.
- Multi-AZ database architecture.
- Encrypted database storage.
- Restricted security group access.
- TLS-verified database connections.
- Automated backups and manual snapshots.
- Separate application and administrator credentials.

## Application Features

The Enterprise HR Management Platform supports:

- Employee registration.
- Employee information retrieval.
- Employee information updates.
- Employee deletion.
- Employee search and filtering.
- Employee status management.
- Application health monitoring.
- Database connectivity monitoring.

Only synthetic employee records are used.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application health |
| GET | /ready | Database readiness |
| GET | /api/employees | List employees |
| GET | /api/employees/{id} | Retrieve employee |
| POST | /api/employees | Create employee |
| PUT | /api/employees/{id} | Update employee |
| DELETE | /api/employees/{id} | Delete employee |

## Security Implementation

- Network segmentation using three infrastructure tiers.
- Security group-based access control.
- No publicly accessible application instances.
- No publicly accessible database.
- No exposed SSH administration port.
- IAM instance profile authentication.
- Application-specific Secrets Manager permissions.
- IMDSv2 enforcement.
- Non-root application service.
- Systemd service hardening.
- EBS and RDS encryption.
- HTTPS client connectivity.
- TLS-verified database connectivity.
- NGINX security headers.
- Restricted database user permissions.

## High Availability and Scalability

The architecture uses:

- Multiple Availability Zones.
- Application Load Balancer health checks.
- Auto Scaling instance replacement.
- CPU target tracking.
- Versioned Launch Templates.
- Golden AMI-based deployment.
- Multi-AZ RDS design.

Application instances are stateless and use a shared
PostgreSQL database.

## Deployment Strategy

The project follows an immutable infrastructure approach:

1. Configure the development EC2 instance.
2. Deploy and validate the application.
3. Create a Golden AMI.
4. Create a Launch Template version.
5. Deploy instances using Auto Scaling.
6. Perform an Instance Refresh for application updates.
7. Validate application health.
8. Retain previous versions for rollback.

## Monitoring and Observability

- EC2 CPU utilization monitoring.
- CloudWatch Agent memory monitoring.
- CloudWatch Agent disk monitoring.
- Centralized NGINX access logs.
- Centralized NGINX error logs.
- Centralized application logs.
- CloudWatch alarms.
- SNS email notifications.
- Automated local log rotation.

## Backup and Disaster Recovery

The project includes exercises covering:

- Automated RDS backups.
- Manual database snapshots.
- Database snapshot restoration.
- Point-in-time recovery.
- Database connectivity validation.
- EC2 instance replacement.
- Application health validation after failures.

Recovery time and recovery point objectives are design
targets rather than measured production guarantees.

## Repository Structure

    aws-enterprise-three-tier-architecture/
    |-- architecture/
    |   `-- architecture.png
    |-- application/
    |   |-- backend/
    |   `-- frontend/
    |-- configuration/
    |   |-- nginx/
    |   |-- systemd/
    |   |-- cloudwatch/
    |   `-- logrotate/
    |-- infrastructure/
    |   |-- networking/
    |   |-- iam/
    |   |-- compute/
    |   `-- database/
    |-- documentation/
    |-- screenshots/
    |-- .gitignore
    `-- README.md

## Infrastructure Documentation

- [Networking](infrastructure/networking/README.md)
- [Identity and Access Management](infrastructure/iam/README.md)
- [Compute Infrastructure](infrastructure/compute/README.md)
- [Database Infrastructure](infrastructure/database/README.md)

## AWS Well-Architected Framework

| Pillar | Implementation |
|---|---|
| Operational Excellence | Monitoring, logging and versioned deployments |
| Security | IAM, private networking, encryption and secrets management |
| Reliability | Multi-AZ design, health checks and recovery exercises |
| Performance Efficiency | Load balancing and dynamic scaling |
| Cost Optimization | Small instances and controlled resource usage |
| Sustainability | Resource right-sizing and lifecycle management |

## Cost Optimization

- Small EC2 and RDS instance classes.
- GP3 storage.
- Single NAT Gateway for laboratory cost reduction.
- Controlled Auto Scaling capacity.
- Limited log retention.
- Removal of temporary recovery resources.
- Resource cleanup after laboratory completion.

## Known Limitations and Future Improvements

This project is a production-style learning environment,
not a fully production-ready application.

Future improvements include:

- CI/CD pipeline automation.
- Terraform or CloudFormation infrastructure provisioning.
- Application authentication and role-based access control.
- AWS WAF integration.
- Redundant NAT Gateways.
- Automatic database secret rotation.
- End-to-end TLS encryption.
- Automated vulnerability scanning.
- Comprehensive load and recovery testing.

## Deployment Method

Infrastructure resources were provisioned manually
using the AWS Management Console.

The repository contains application source code,
server configuration files and infrastructure documentation.

AWS resource identifiers, credentials and sensitive
configuration values are excluded or must be replaced
with environment-specific values.

The architecture diagram is a logical representation.
Subnet CIDRs and Availability Zone labels should be
validated against the deployed environment.

## Skills Demonstrated

- AWS Cloud Engineering
- Enterprise Network Architecture
- Linux System Administration
- Infrastructure Security
- Application Deployment
- High Availability Design
- Auto Scaling and Load Balancing
- Database Administration
- Monitoring and Observability
- Disaster Recovery
- Infrastructure Troubleshooting
- Technical Documentation

## Author

Evindu Senanayake

Cloud Engineering | AWS | Linux | DevOps

GitHub: https://github.com/evindu-eranjan

## Disclaimer

This project was developed for educational and professional
portfolio purposes using synthetic application data.
