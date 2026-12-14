# Runbook: Azure dev deployment

## Prerequisites
Azure subscription, contributor-equivalent scoped permissions for initial provisioning, Microsoft Entra identity, Azure CLI, Terraform >=1.9, kubectl, Helm and Flux CLI. Use an approved deployment identity; do not use a personal global administrator.

## 1. Login and subscription
```bash
az login
az account set --subscription <SUBSCRIPTION_ID>
az account show
```

## 2. Bootstrap state
Follow `infrastructure/bootstrap/README.md`. Configure storage RBAC, blob versioning, soft delete and network restrictions.

## 3. Configure environment
```bash
cd infrastructure/environments/dev
cp example.tfvars terraform.tfvars
# Edit globally unique ACR and Key Vault names.
terraform init   -backend-config="resource_group_name=<STATE_RG>"   -backend-config="storage_account_name=<STATE_ACCOUNT>"   -backend-config="container_name=tfstate"   -backend-config="key=dev/aegis.tfstate"
terraform fmt -check
terraform validate
terraform plan -var-file=terraform.tfvars -out=tfplan
terraform show tfplan
```

## 4. Apply
Only after review and approval:
```bash
terraform apply tfplan
```

## 5. Connect and verify
```bash
az aks get-credentials -g rg-aegis-dev-uksouth -n aks-aegis-dev
kubectl get nodes
```

## 6. Build and push
```bash
ACR=$(terraform output -raw acr_login_server)
az acr login --name <ACR_RESOURCE_NAME>
docker build -f ../../../apps/portfolio-api/Dockerfile -t "$ACR/portfolio-api:1.0.0" ../../../
docker push "$ACR/portfolio-api:1.0.0"
```

## 7. Deploy for a controlled dev test
```bash
helm upgrade --install portfolio-api ../../../deploy/helm/portfolio-api   --namespace aegis-dev --create-namespace   --set image.repository="$ACR/portfolio-api"   --set image.tag=1.0.0
kubectl rollout status deployment/portfolio-api-portfolio-api -n aegis-dev
```

## Important
This manual Helm command is a dev smoke-test path. The intended steady-state deployment is Flux GitOps. Before using Flux, update the Git source URL and ACR values, configure source authentication, and verify the chart path. The sample staging/production private clusters cannot be reached without private network/DNS and approved operator connectivity.

## 8. Cost and cleanup
AKS nodes, ACR, Key Vault and networking can incur charges. For dev teardown, review impact and run:
```bash
terraform plan -destroy -var-file=terraform.tfvars
terraform destroy -var-file=terraform.tfvars
```
Never destroy shared state resources or production resources as part of a lab.
