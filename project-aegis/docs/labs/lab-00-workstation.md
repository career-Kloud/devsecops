# Lab 0 – Workstation and repository setup

## Objectives
Lab 0 – Workstation and repository setup with an auditable, reproducible engineering outcome.

## Steps
Install Git, Python 3.12, Docker, Terraform, Azure CLI, kubectl, Helm, Flux, Checkov, Trivy, Syft, Cosign and Conftest. Clone the repository. Create a virtual environment and install `pip install -e ".[dev]"`. Run `pytest -q` and `ruff check .`.

## Validation / expected solution
All tests pass; lint is clean; tool versions are recorded in your lab notes.

## Safety notes
Do not install tools with unpinned curl scripts on production agents. Use managed, versioned build images.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
