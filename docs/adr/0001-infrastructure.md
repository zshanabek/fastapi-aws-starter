# ADR-001: Initial Infrastructure

Status: Accepted
Date: 2026-11-22

## Context

We need a simple, reproducible environment
for developing and deploying a FastAPI application.

## Decision

- FastAPI for the API.
- PostgreSQL for persistence.
- Docker Compose for local development.
- Terraform for infrastructure provisioning.
- AWS EC2 for the initial deployment.

## Consequences

Positive:
- Low architectural complexity.
- Easy local development.
- Infrastructure defined as code.

Negative:
- Single point of failure.
- Manual application deployment.
- Database and application share one host.

## Future Improvements

- Move PostgreSQL to RDS.
- Migrate application to ECS Fargate.
- Add CI/CD with GitHub Actions.
- Add observability.
