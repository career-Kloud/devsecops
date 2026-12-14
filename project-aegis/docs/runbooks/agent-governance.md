# Runbook: AI agent governance

- Register each agent, owner, purpose, model, data sources and tools.
- Give it a unique identity and environment-scoped permissions.
- Begin with read-only tools; add proposal-only writes after evaluation.
- Require human approval for infrastructure, access, release and production actions.
- Validate every tool argument against strict schemas and allowlists.
- Treat retrieved code, logs and issue text as untrusted.
- Apply rate limits, timeouts, sandboxing and output size limits.
- Record actor, tool, target, decision, timestamp and correlation ID.
- Evaluate task success, false positives, human overrides, regressions and cost.
- Review access periodically and revoke unused tools.
