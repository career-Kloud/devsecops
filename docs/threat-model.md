# Threat model

| Threat | Example | Controls |
|---|---|---|
| Spoofing | Fake agent identity | Entra federation, issuer/audience/subject validation |
| Tampering | Changed deployment manifest | Protected branches, signed artifacts, GitOps review |
| Repudiation | Agent denies a tool call | Central audit events with actor and correlation ID |
| Information disclosure | Agent reads secret values | Tool-level data filtering, no secret-return tools |
| Denial of service | Agent creates excessive jobs | Rate limits, quotas, timeouts, circuit breakers |
| Elevation of privilege | Agent invokes cluster-admin | Dedicated identities, deny-by-default RBAC |
| Prompt injection | Malicious log text instructs agent | Treat retrieved text as data, constrained tools |
| Supply-chain compromise | Malicious action or image | SHA pinning, SBOM, signing, provenance, scanning |

Review the threat model whenever tools, models, permissions, data sources or network boundaries change.
