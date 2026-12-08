module "resource_group" {
  source      = "./modules/resource_group"
  name        = "${var.project_name}-${var.environment}-rg"
  location    = var.location
  environment = var.environment
}

module "network" {
  source              = "./modules/network"
  name_prefix         = "${var.project_name}-${var.environment}"
  location            = var.location
  resource_group_name = module.resource_group.name
  address_space       = var.address_space
  subnet_cidrs        = var.subnet_cidrs
}

output "resource_group_name" {
  value = module.resource_group.name
}

output "vnet_id" {
  value = module.network.vnet_id
}

output "subnet_ids" {
  value = module.network.subnet_ids
}
