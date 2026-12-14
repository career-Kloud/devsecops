# Lab 8 – AI agents and MCP

## Objectives
Lab 8 – AI agents and MCP with an auditable, reproducible engineering outcome.

## Steps
Run `python -m aegis_agents.demo`. Start MCP server with `python -m aegis_mcp.server`. Connect using a local MCP client. Call read-only status and findings tools, then create a proposal. Attempt an unsupported privileged operation.

## Validation / expected solution
Agent classifies failures; MCP tools validate input; proposal is recorded; no apply/deploy tool exists.

## Safety notes
MCP sample backends return demo data. Add OAuth, TLS, durable audit storage and API adapters before remote enterprise use.

## Evidence to retain
- Commands and tool versions
- Test and scan output
- Relevant PR or change reference
- Screenshots or logs with secrets and sensitive data redacted
- Short reflection: what failed, why, and what you changed
