# Runbook: pipeline or application incident

1. Acknowledge alert and identify service owner.
2. Record incident ID, start time, affected environment and deployment version.
3. Check recent commits, pipeline run, image digest and Flux reconciliation status.
4. Inspect Kubernetes events, pod status, logs, metrics and traces.
5. Assess customer/business impact and security implications.
6. Stop promotion if release integrity is uncertain.
7. Roll back to last known-good immutable artifact using the approved change process.
8. Preserve pipeline, Git, agent and platform audit evidence.
9. If agent misuse is suspected, disable its identity/tool grant and preserve logs.
10. Recover, validate SLOs and communicate resolution.
11. Complete root-cause analysis and create corrective actions.
