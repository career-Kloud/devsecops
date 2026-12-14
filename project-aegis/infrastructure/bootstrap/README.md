# Terraform state bootstrap

Create a dedicated storage account and private access controls before configuring remote state. Example bootstrap commands (adapt names, region, network and policy):

```bash
az group create -n rg-aegis-tfstate -l uksouth
az storage account create -n <globally-unique-name> -g rg-aegis-tfstate -l uksouth --sku Standard_GRS --kind StorageV2 --https-only true --min-tls-version TLS1_2
az storage container create --name tfstate --account-name <globally-unique-name> --auth-mode login
```

Enable blob versioning, soft delete, private endpoint/network restrictions and least-privilege data-plane RBAC. Use Entra authentication, not account keys. The example commands are a bootstrap starting point; validate current Azure CLI flags and your organisation's baseline.
