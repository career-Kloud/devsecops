# Lab 5 – Helm and Kubernetes security

## Objectives
Lab 5 – Helm and Kubernetes security with an auditable, reproducible engineering outcome.

## Steps
Run `helm lint deploy/helm/portfolio-api`; render templates with `helm template`. Inspect non-root context, read-only root filesystem, dropped capabilities, probes, limits and NetworkPolicy. Deploy into a disposable namespace.

## Validation / expected solution
Rendered manifests meet restricted workload expectations; deployment becomes Ready; service responds.

## Safety notes
The example ingress is intentionally omitted. Add approved ingress, TLS, WAF and network controls for a real service.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
