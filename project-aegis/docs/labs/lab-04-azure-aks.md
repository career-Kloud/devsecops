# Lab 4 – Azure foundations and AKS

## Objectives
Lab 4 – Azure foundations and AKS with an auditable, reproducible engineering outcome.

## Steps
Bootstrap remote state. Configure dev tfvars. Authenticate with Azure. Run init, validate, plan and obtain approval before apply. Connect to AKS and inspect nodes, OIDC issuer and workload identity settings.

## Validation / expected solution
AKS nodes Ready; ACR and Key Vault exist; OIDC issuer enabled; state stored remotely.

## Safety notes
Dev uses a public control-plane endpoint for lab accessibility. Production requires private cluster networking, private DNS and a secure operator path.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
