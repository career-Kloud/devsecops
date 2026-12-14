resource "azurerm_kubernetes_cluster" "this" {
  name                = var.name
  location            = var.location
  resource_group_name = var.resource_group_name
  dns_prefix          = "${var.name}-dns"
  sku_tier            = "Standard"
  private_cluster_enabled = var.private_cluster_enabled

  identity { type = "SystemAssigned" }

  oidc_issuer_enabled       = true
  workload_identity_enabled = true

  default_node_pool {
    name                 = "system"
    vm_size              = var.vm_size
    node_count           = var.node_count
    auto_scaling_enabled = true
    min_count            = var.min_count
    max_count            = var.max_count
    vnet_subnet_id       = var.subnet_id
    upgrade_settings { max_surge = "33%" }
  }

  network_profile {
    network_plugin    = "azure"
    network_policy    = "azure"
    load_balancer_sku = "standard"
  }

  azure_active_directory_role_based_access_control {
    azure_rbac_enabled = true
  }

  tags = var.tags
}
