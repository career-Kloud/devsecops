# Flux GitOps

Bootstrap Flux against this repository using an approved cluster identity. The example below assumes Flux CLI is installed and the repository is reachable by the cluster.

```bash
flux check --pre
flux bootstrap github \
  --owner="$GITHUB_ORG" \
  --repository="project-aegis" \
  --branch="main" \
  --path="gitops/clusters/dev" \
  --personal=false
```

Use GitHub App or workload identity-based credentials according to enterprise policy. Do not commit personal access tokens.

After bootstrap, Flux reconciles `gitops/clusters/dev`. Configure repository authentication and network access before use.
