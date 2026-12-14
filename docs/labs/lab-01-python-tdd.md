# Lab 1 – Python API and TDD

## Objectives
Lab 1 – Python API and TDD with an auditable, reproducible engineering outcome.

## Steps
Run the API tests. Add a test for listing portfolios and one for deleting a portfolio. Implement the minimum endpoint logic. Add validation for portfolio IDs and test duplicate handling. Run `pytest -q`.

## Validation / expected solution
Health/readiness, create, list, retrieve, duplicate conflict, invalid currency and not-found behaviours pass. Tests must be isolated and repeatable.

## Safety notes
See `apps/portfolio-api/src/aegis_api/` and `apps/portfolio-api/tests/`.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
