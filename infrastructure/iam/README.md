# Identity and Access Management

## EC2 Application Role

Role name: Enterprise3TierEC2Role

## AWS Managed Policies

- AmazonSSMManagedInstanceCore
- CloudWatchAgentServerPolicy

## Custom Inline Policy

Policy name: Enterprise3TierDatabaseSecretAccess

The policy restricts database secret access to the
application-specific Secrets Manager secret.

Allowed actions:

- secretsmanager:GetSecretValue
- secretsmanager:DescribeSecret

## Security Controls

- EC2 instance profile authentication.
- Temporary AWS credentials.
- No hardcoded AWS access keys.
- IMDSv2 required.
- Metadata response hop limit set to 1.
- Application and database administrator credentials separated.
- No administrative IAM permissions assigned to the application.

## Production Improvements

Replace broad managed policies with more narrowly scoped
custom policies where operational requirements permit.
