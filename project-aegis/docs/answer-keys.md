# Lab answer key and expected solutions

## Lab 0
Python environment installs editable package; tests discover API and agent suites. If imports fail, check package installation and `pythonpath` in pyproject.

## Lab 1
Use SQLAlchemy session dependency, unique primary key for portfolio_id, Pydantic constraints and 409 conflict response. Test setup must reset DB state. For production, use Alembic migrations rather than create_all.

## Lab 2
Image runs as non-root `app`; root filesystem is read-only in Kubernetes deployment. SQLite in `/tmp` is ephemeral; replace with managed database for production.

## Lab 3
Use modules for resource group, VNet/subnet, ACR, Key Vault and AKS. Use environment-specific backend key. Review plan before apply. Avoid embedding secret values in tfvars.

## Lab 4
Enable AKS OIDC issuer and workload identity. Create federated identity credentials matching issuer, subject and audience. Scope Azure RBAC to exact resource. Test token exchange from a dedicated service account.

## Lab 5
Helm templates include security context, probes, resource limits and NetworkPolicy. Add admission policy and test rendered YAML with Conftest. Review namespace selector and ingress policy to match cluster CNI.

## Lab 6
CI gates tests, lint and scanners. Pin actions to immutable SHAs. Add dependency lock files, SCA, SBOM, signature and provenance. Use separate build and deploy identities.

## Lab 7
Flux watches Git desired state and reconciles HelmRelease. A Git revert is the preferred rollback. Keep secrets outside Git; use SOPS or an approved external secret integration.

## Lab 8
Deterministic policy makes the decision; LLM output is advisory. Tool server exposes only read operations and proposal creation. Add identity and audit persistence before remote access.

## Lab 9
OpenTelemetry emits traces to Collector and Tempo. Prometheus scrapes Collector metrics. Loki receives logs when a log pipeline is configured. Define DORA event schema and avoid calculating metrics from manually guessed values.

## Lab 10
Demonstrate provenance from commit to artifact digest and deployment. The agent proposes; a human approves; regular pipeline deploys. Retain review and audit evidence.
