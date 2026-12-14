# Lab 7 – Flux GitOps

## Objectives
Lab 7 – Flux GitOps with an auditable, reproducible engineering outcome.

## Steps
Install Flux CLI, bootstrap a dev cluster using a GitHub App or approved credential, update the repository URL and ACR values, and reconcile the Kustomization. Change a replica count in Git and observe reconciliation.

## Validation / expected solution
Flux reports Ready; HelmRelease reconciles; drift is corrected from Git desired state.

## Safety notes
The included source URL and registry names are placeholders. Configure authentication and verify chart path before reconciliation.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
