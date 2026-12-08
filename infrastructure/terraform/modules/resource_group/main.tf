variable "name" {
  type = string
}

variable "location" {
  type = string
}

variable "environment" {
  type = string
}

resource "azurerm_resource_group" "this" {
  name     = var.name
  location = var.location
  tags = {
    project     = "cybershield-europe"
    environment = var.environment
    managed_by  = "terraform-reference"
  }
}

output "name" {
  value = azurerm_resource_group.this.name
}

output "location" {
  value = azurerm_resource_group.this.location
}
