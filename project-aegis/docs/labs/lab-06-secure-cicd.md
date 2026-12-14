# Lab 6 – Secure CI/CD and supply chain

## Objectives
Lab 6 – Secure CI/CD and supply chain with an auditable, reproducible engineering outcome.

## Steps
Open a feature branch and PR. Observe tests, lint, secret scan, filesystem scan and Checkov. Add SBOM generation with Syft and image scanning. Pin all third-party actions by full commit SHA before production.

## Validation / expected solution
PR checks are required; image is scanned; SBOM is archived; build is traceable to commit SHA.

## Safety notes
Do not allow PR workflows from forks to access secrets or privileged deployment identities.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
