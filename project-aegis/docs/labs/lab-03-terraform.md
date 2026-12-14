# Lab 3 – Terraform module engineering

## Objectives
Lab 3 – Terraform module engineering with an auditable, reproducible engineering outcome.

## Steps
Inspect resource-group, network, ACR, Key Vault and AKS modules. Add mandatory tags and input validation. Run `terraform fmt -recursive`, `terraform init -backend=false`, `terraform validate` in each environment. Review Checkov output.

## Validation / expected solution
Modules are reusable; names are unique; no secrets in state inputs; all environment plans are reviewed.

## Safety notes
Remote backend bootstrap is separate. Never share state between environments.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
