# Project AEGIS
AI-Enabled Governance, Engineering and Intelligent Software Delivery Platform

A runnable reference implementation for an AI-first DevSecOps platform in a regulated environment.

## What works in this repository

- Local FastAPI portfolio service with persistent SQLite storage, health/readiness endpoints and tests.
- Deterministic pipeline/security agents with policy-gated remediation proposals.
- MCP server exposing read-only status/findings tools and a proposal-only write tool.
- Terraform modules for Azure resource group, network, ACR, Key Vault and AKS.
- Helm chart with non-root security context, probes, resource requests/limits and NetworkPolicy.
- GitHub Actions CI, security, Terraform validation and release workflows.
- Flux GitOps sample.
- OPA/Conftest policies.
- OpenTelemetry collector, Prometheus, Grafana, Loki and Tempo local observability stack.
- Azure DevOps validation pipeline.
- Step-by-step labs, answer keys, runbooks and interview exercises.

## Important deployment boundaries

This is a reference implementation, not a pre-approved production deployment. Review the threat model, costs, regional availability, Azure quotas, private networking, identity federation, data residency, retention and organisational controls before production use.

The default local profile is intentionally safe and does not require cloud credentials. The Azure Terraform configuration creates billable resources. Production deployment requires separate identities, remote state, private endpoints, private AKS access, approved network egress, managed secrets, policy gates and change approvals.

The MCP server does not execute Terraform apply, deploy to production, change IAM, or run arbitrary shell commands. Its write operation only creates a remediation proposal.

## Quick start: local development

Requirements: Docker and Docker Compose, or Python 3.12+.

```bash
cp .env.example .env
docker compose up --build
```

Open:
- API: http://localhost:8000
- OpenAPI: http://localhost:8000/docs
- Grafana: http://localhost:3000 (admin / value from `.env`)
- Prometheus: http://localhost:9090

Try:
```bash
curl http://localhost:8000/health
curl http://localhost:8000/ready
curl -X POST http://localhost:8000/portfolios \
  -H 'Content-Type: application/json' \
  -d '{"portfolio_id":"P100","name":"Growth Portfolio","currency":"GBP"}'
curl http://localhost:8000/portfolios/P100
```

## Python development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
ruff check .
uvicorn aegis_api.main:app --reload
```

## Run agents and MCP

```bash
python -m aegis_agents.demo
python -m aegis_mcp.server
```

MCP uses stdio by default. Connect it only to an MCP client you trust. For remote deployments, add an authenticated transport gateway, OAuth/OIDC validation, TLS, rate limits, network restrictions and central audit export.

## Azure deployment overview

1. Create a dedicated Terraform state storage account using the bootstrap instructions.
2. Authenticate with an approved Azure identity.
3. Configure the dev environment variables.
4. Run Terraform fmt, init, validate, plan and apply.
5. Build and push the application image to ACR.
6. Connect to AKS using an approved operator identity.
7. Install Flux and configure the Git repository source.
8. Deploy the Helm release through Flux.
9. Validate workload identity and Key Vault integration before enabling application secrets.
10. Configure production approvals and monitoring retention.

See `docs/labs/` and `docs/runbooks/azure-deployment.md`.

## Repository map

```text
project-aegis/
├── apps/portfolio-api/          # FastAPI application
├── agents/                      # deterministic agents and MCP server
├── infrastructure/              # Terraform modules and environments
├── deploy/helm/portfolio-api/   # Helm chart
├── gitops/                      # Flux source and Kustomizations
├── security/                    # OPA, Semgrep and scanner config
├── observability/               # OTel, Prometheus, Grafana, Loki, Tempo
├── .github/workflows/           # CI, security, Terraform, release
├── azure-pipelines/             # Azure DevOps validation
├── tests/                       # integration and BDD
└── docs/                         # architecture, labs, runbooks, answer keys
```

## Useful commands

```bash
make help
make test
make lint
make security
make docker-build
make compose-up
make compose-down
```

## License

Internal training/reference use. Review third-party tool and image licenses before redistribution.
