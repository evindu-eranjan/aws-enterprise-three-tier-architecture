# AWS Networking Architecture

## Overview

The application uses a three-tier VPC architecture
distributed across two Availability Zones in ap-southeast-1.

## Network Components

| Component | Configuration |
|---|---|
| VPC | Dedicated enterprise VPC |
| Public subnets | Two Availability Zones |
| Private application subnets | Two Availability Zones |
| Isolated database subnets | Two Availability Zones |
| Internet Gateway | Public internet connectivity |
| NAT Gateway | Private application outbound connectivity |
| Elastic IP | NAT Gateway public address |

## Route Tables

| Tier | Destination | Target |
|---|---|---|
| Public | VPC CIDR | Local |
| Public | 0.0.0.0/0 | Internet Gateway |
| Application | VPC CIDR | Local |
| Application | 0.0.0.0/0 | NAT Gateway |
| Database | VPC CIDR | Local |

## Security Groups

| Security Group | Inbound Port | Source |
|---|---|---|
| enterprise-alb-sg | 80 | Authorized client IP |
| enterprise-alb-sg | 443 | Authorized client IP |
| enterprise-app-sg | 80 | enterprise-alb-sg |
| enterprise-db-sg | 5432 | enterprise-app-sg |

## Outbound Rules

- ALB: TCP 80 to application security group.
- Application: TCP 80 and 443 for outbound connectivity.
- Application: TCP 5432 to database security group.
- Database: No outbound initiation required for application responses.

## Security Design

- Application instances have no public IP addresses.
- Database instances are not publicly accessible.
- SSH access is not exposed.
- EC2 administration uses AWS Systems Manager Session Manager.
- Database subnets have no direct internet route.

## Cost and Availability Trade-off

A single NAT Gateway is used to reduce laboratory costs.
A production environment requiring resilient outbound
connectivity should evaluate redundant NAT Gateways
across Availability Zones.

## Deployment Method

All networking resources were provisioned manually
using the AWS Management Console.
