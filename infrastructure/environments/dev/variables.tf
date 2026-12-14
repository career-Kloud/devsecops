variable "location" {
  type = string
  default = "uksouth"
}
variable "acr_name" {
  type = string
  description = "Globally unique ACR name, 5-50 alphanumeric characters."
}
variable "key_vault_name" {
  type = string
  description = "Globally unique Key Vault name."
}
variable "vm_size" {
  type = string
  default = "Standard_D2s_v5"
}
