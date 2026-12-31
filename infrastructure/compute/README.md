# Compute and Load Balancing Infrastructure

## EC2 Configuration

| Setting | Value |
|---|---|
| Operating System | Amazon Linux 2023 |
| Instance Type | t3.micro |
| Root Volume | 20 GiB gp3 |
| EBS Encryption | Enabled |
| Public IP | Disabled |
| IAM Role | Enterprise3TierEC2Role |
| Metadata | IMDSv2 required |
| Monitoring | Detailed monitoring |
| Remote Access | Session Manager |

## Golden AMI

- enterprise-hr-golden-ami-v1.0
- enterprise-hr-golden-ami-v2.0

Version 2 includes application monitoring,
centralized logging and log rotation.

## Launch Template

Name: enterprise-hr-launch-template

Version 2 references the updated Golden AMI.

## Auto Scaling Group

| Setting | Value |
|---|---|
| Name | enterprise-hr-asg |
| Minimum Capacity | 2 |
| Desired Capacity | 2 |
| Maximum Capacity | 4 |
| Scaling Policy | Target Tracking |
| CPU Target | 50% |
| Health Check Grace Period | 300 seconds |
| Health Checks | EC2 and ELB |

## Application Load Balancer

| Setting | Value |
|---|---|
| Name | enterprise-hr-alb |
| Scheme | Internet-facing |
| IP Address Type | IPv4 |
| HTTP Listener | Port 80, redirect to HTTPS |
| HTTPS Listener | Port 443 |
| Certificate | AWS Certificate Manager |
| Target Group | enterprise-hr-tg |

## Target Group

| Setting | Value |
|---|---|
| Target Type | Instance |
| Protocol | HTTP |
| Port | 80 |
| Health Check Path | /health |
| Health Check Interval | 30 seconds |
| Health Check Timeout | 5 seconds |
| Healthy Threshold | 2 |
| Unhealthy Threshold | 2 |
| Deregistration Delay | 300 seconds |

## Application Services

- NGINX serves the frontend and proxies API requests.
- FastAPI runs on localhost port 8000.
- Systemd manages the application service.
- CloudWatch Agent collects metrics and logs.

## Deployment Strategy

The infrastructure follows an immutable deployment model:

1. Update the development instance.
2. Test the application.
3. Create a versioned Golden AMI.
4. Create a new Launch Template version.
5. Perform an Auto Scaling Instance Refresh.
6. Validate application health.
7. Retain the previous version for rollback.
