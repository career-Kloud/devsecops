# Interview question bank

## Beginner
1. What is DevOps and how does platform engineering extend it?
2. Explain CI versus continuous delivery versus continuous deployment.
3. What are Terraform providers, modules, state and backends?
4. What is a Kubernetes Deployment, Pod, Service and ConfigMap?
5. Explain TDD and BDD.
6. What is GitOps and how does reconciliation work?
7. What are SAST, DAST and SCA?
8. What is an SBOM and why is it useful?
9. Explain metrics, logs and traces.
10. What is MCP?

## Advanced
1. Design an enterprise developer platform for 100 teams in a regulated investment organisation.
2. How do you isolate Terraform state and deployment identities across environments?
3. How do you prove that a production image came from an approved source commit?
4. How do you stop an agent from escalating privileges through MCP?
5. How do you defend against prompt injection in logs and retrieved documentation?
6. How would you migrate legacy CI/CD to GitHub Actions without disrupting releases?
7. How would you implement workload identity federation for AKS workloads?
8. How do you reconcile Terraform drift and Kubernetes drift?
9. How would you design SLOs and error budgets for the developer platform?
10. What evidence would you produce for an audit of a production deployment?

## Model answer guidance
Use: requirements -> architecture -> identity/security -> implementation -> failure modes -> operational evidence -> trade-offs. Avoid claiming that an LLM is an authorisation boundary. Explain how the control is enforced outside the model.
