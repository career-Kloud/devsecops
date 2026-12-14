variable "name" {
  type = string
}
variable "location" {
  type = string
}
variable "resource_group_name" {
  type = string
}
variable "subnet_id" {
  type = string
}
variable "vm_size" {
  type = string
  default = "Standard_D2s_v5"
}
variable "node_count" {
  type = number
  default = 2
}
variable "min_count" {
  type = number
  default = 2
}
variable "max_count" {
  type = number
  default = 4
}
variable "private_cluster_enabled" {
  type = bool
  default = false
}
variable "tags" {
  type = map(string)
  default = {}
}
