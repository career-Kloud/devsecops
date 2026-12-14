.PHONY: help install test lint security docker-build compose-up compose-down terraform-fmt terraform-validate
help:
	@echo "install test lint security docker-build compose-up compose-down terraform-fmt terraform-validate"
install:
	python -m pip install -e ".[dev]"
test:
	pytest -q
lint:
	ruff check .
security:
	@command -v gitleaks >/dev/null && gitleaks detect --no-git || echo "Install gitleaks to run secret scan"
	@command -v checkov >/dev/null && checkov -d infrastructure || echo "Install checkov to scan IaC"
docker-build:
	docker build -f apps/portfolio-api/Dockerfile -t aegis-portfolio-api:local .
compose-up:
	docker compose up --build -d
compose-down:
	docker compose down
terraform-fmt:
	terraform fmt -recursive infrastructure
terraform-validate:
	@find infrastructure/environments -mindepth 1 -maxdepth 1 -type d -exec sh -c 'cd "$$1" && terraform init -backend=false && terraform validate' _ {} \;
