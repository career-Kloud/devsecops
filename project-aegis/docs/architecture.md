# AEGIS architecture

## Logical layers

1. Developer experience: GitHub Enterprise, service templates and developer portal.
2. AI assistance: agents analyse work and call approved tools.
3. Control plane: MCP adapters, identity, RBAC, policy, approval and audit.
4. Delivery: GitHub Actions builds/tests/scans/signs immutable artifacts.
5. Artifact plane: ACR reference registry and optional JFrog Artifactory/Xray.
6. Runtime: AKS, Helm and Flux GitOps reconciliation.
7. Observability: OpenTelemetry, Prometheus, Loki, Tempo and Grafana.

## Trust boundaries

- Pull request code is untrusted.
- CI has no standing production administrator rights.
- Agents cannot call arbitrary shell commands or production deployment APIs.
- MCP write operations create proposals only.
- Production changes require protected environment approval and independently controlled identity.
- Telemetry must avoid secrets, personal data and sensitive investment information.

## Deployment model

Local Compose is for learning. Azure Terraform creates a dev cluster and supporting resources. Staging/production examples use private AKS and private Key Vault access; they require private DNS, network connectivity, operator access and an approved deployment path that this repository does not create automatically.
