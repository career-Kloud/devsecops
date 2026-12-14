# Security model

## Identity
Use Microsoft Entra ID, managed identities and workload identity federation. Avoid long-lived client secrets. Scope identities to individual environments and operations.

## CI
Use read-only permissions by default. Pin third-party GitHub Actions to full commit SHAs before production. Never expose secrets to forked PR code. Separate build, publish and deploy identities.

## Agents
Treat model output, retrieved documents, source files, issue descriptions and logs as untrusted. Enforce tool allowlists and authorisation in deterministic services, not in prompts. Apply request validation, rate limits, timeouts, sandboxing, audit and human approval.

## Kubernetes
Use restricted Pod Security Standards, non-root users, read-only root filesystem, dropped Linux capabilities, resource requests/limits, NetworkPolicy, namespace boundaries and admission policies.

## Supply chain
Generate SBOM, scan dependencies and images, sign images, verify provenance and deploy immutable digests. Document risk-based exceptions with owner, ticket and expiry.

## Production gaps to close
Private AKS networking and private DNS, private endpoints, egress firewall, SIEM integration, log immutability/retention, backup and restore tests, disaster recovery, vulnerability SLAs, policy exception workflow, penetration testing and independent security review.
