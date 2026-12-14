variable "location" {
  type = string
  default = "uksouth"
}
variable "acr_name" {
  type = string
}
variable "key_vault_name" {
  type = string
}
variable "vm_size" {
  type = string
  default = "Standard_D4s_v5"
}
