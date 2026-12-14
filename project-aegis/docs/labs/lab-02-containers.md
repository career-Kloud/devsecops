# Lab 2 – Docker and local runtime

## Objectives
Lab 2 – Docker and local runtime with an auditable, reproducible engineering outcome.

## Steps
Build with `make docker-build`. Run the container on port 8000. Check `/health`, create a portfolio and inspect container user and filesystem permissions. Then run `docker compose up --build`.

## Validation / expected solution
Non-root container, health endpoint, API works; Grafana and Prometheus are reachable.

## Safety notes
The sample SQLite volume is for local training only. Use managed persistent storage and a supported database for production.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
