output "resource_group_name" { value = module.resource_group.name }
output "aks_name" { value = module.aks.name }
output "acr_login_server" { value = module.acr.login_server }
output "key_vault_name" { value = module.key_vault.name }
output "aks_oidc_issuer_url" { value = module.aks.oidc_issuer_url }
