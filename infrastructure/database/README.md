# Database Infrastructure

## Amazon RDS PostgreSQL

| Setting | Design Configuration |
|---|---|
| DB Instance Identifier | enterprise-3tier-postgres |
| Engine | PostgreSQL |
| Instance Class | db.t4g.micro |
| Deployment | Multi-AZ DB instance |
| Storage Type | gp3 |
| Storage Encryption | Enabled |
| Public Access | Disabled |
| Database Port | 5432 |
| Backup Retention | 7 days |
| Deletion Protection | Enabled |
| Security Group | enterprise-db-sg |

## Database Structure

- Database: enterprise_hr
- Schema: hr
- Table: employees
- Application user: enterprise_app

## Employee Table

| Column | Data Type |
|---|---|
| id | BIGINT IDENTITY |
| name | VARCHAR(100) |
| email | VARCHAR(255), UNIQUE |
| department | VARCHAR(100) |
| position | VARCHAR(100) |
| status | VARCHAR(20) |
| created_at | TIMESTAMP WITH TIME ZONE |

## Database Security

- Isolated database subnets.
- Restricted application database user.
- Separate administrator and application credentials.
- AWS Secrets Manager integration.
- TLS certificate verification using sslmode=verify-full.
- SQLAlchemy connection pooling.
- Parameterized database operations.

## Backup and Recovery

- Automated RDS backups.
- Manual database snapshots.
- Point-in-time recovery exercises.
- Snapshot restoration exercises.
- Multi-AZ failover exercise.

## Known Limitations

Automatic application secret rotation is not enabled.
The application currently caches database credentials
for the lifetime of the application process.

Production deployment requires rotation-compatible
credential refresh and database connection recovery.

## Data Privacy

Only synthetic employee records are used.
Real employee information must not be stored in this
demonstration environment.
