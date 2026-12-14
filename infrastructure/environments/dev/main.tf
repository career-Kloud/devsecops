module "resource_group" {
  source   = "../../modules/resource-group"
  name     = "rg-aegis-dev-uksouth"
  location = var.location
  tags     = local.tags
}
module "network" {
  source              = "../../modules/network"
  name                = "vnet-aegis-dev"
  location            = var.location
  resource_group_name = module.resource_group.name
  tags                = local.tags
}
module "acr" {
  source              = "../../modules/acr"
  name                = var.acr_name
  location            = var.location
  resource_group_name = module.resource_group.name
  sku                 = "Basic"
  tags                = local.tags
}
module "key_vault" {
  source              = "../../modules/key-vault"
  name                = var.key_vault_name
  location            = var.location
  resource_group_name = module.resource_group.name
  public_network_access_enabled = true
  tags                = local.tags
}
module "aks" {
  source              = "../../modules/aks"
  name                = "aks-aegis-dev"
  location            = var.location
  resource_group_name = module.resource_group.name
  subnet_id           = module.network.aks_subnet_id
  vm_size             = var.vm_size
  node_count          = 2
  min_count           = 2
  max_count           = 4
  private_cluster_enabled = false
  tags                = local.tags
}
locals {
  tags = {
    project = "project-aegis"
    environment = "dev"
    managed_by = "terraform"
  }
}

resource "azurerm_role_assignment" "aks_acr_pull" {
  scope                = module.acr.id
  role_definition_name = "AcrPull"
  principal_id         = module.aks.kubelet_identity_object_id
  principal_type       = "ServicePrincipal"
}
