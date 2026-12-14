# Runbook: local development

1. Install Docker Desktop or Docker Engine with Compose.
2. Clone the repository.
3. Copy `.env.example` to `.env` and change the local Grafana password.
4. Run `docker compose up --build -d`.
5. Check `docker compose ps`.
6. Call `/health` and `/ready`.
7. Create and retrieve a portfolio using the README curl commands.
8. Open Grafana and verify Prometheus, Loki and Tempo datasources.
9. View logs with `docker compose logs -f portfolio-api`.
10. Stop using `docker compose down`. Use `docker compose down -v` only when you intend to delete local data.

Troubleshooting:
- Port conflict: change the host-side port mapping.
- API database permission: ensure the container writable `/tmp` volume is mounted.
- Grafana login: inspect `.env`.
- Telemetry: set OTEL_ENABLED=true and verify collector connectivity; the sample Compose app has telemetry disabled by default.
