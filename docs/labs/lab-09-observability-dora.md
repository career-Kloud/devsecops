# Lab 9 – Observability and DORA

## Objectives
Lab 9 – Observability and DORA with an auditable, reproducible engineering outcome.

## Steps
Start Compose. Open Grafana and inspect provisioned datasources. Send OTLP traces after enabling instrumentation and verify Tempo. Add a dashboard for deployment frequency, lead time, change fail rate and recovery time using real event data.

## Validation / expected solution
Metrics, logs and traces are correlated by service and trace ID; DORA definitions and event windows are documented.

## Safety notes
The Compose stack is a local lab profile, not a highly available or hardened telemetry platform.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
