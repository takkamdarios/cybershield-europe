variable "project_name" {
  type        = string
  description = "Short project prefix"
  default     = "cybershield"
}

variable "location" {
  type        = string
  description = "Azure region"
  default     = "westeurope"
}

variable "environment" {
  type        = string
  description = "Environment label"
  default     = "lab"
}

variable "address_space" {
  type        = list(string)
  description = "Reference VNet CIDR (documentation-aligned)"
  default     = ["10.50.0.0/16"]
}

variable "subnet_cidrs" {
  type = map(string)
  default = {
    gateway    = "10.50.1.0/24"
    app        = "10.50.2.0/24"
    monitoring = "10.50.3.0/24"
    data       = "10.50.4.0/24"
  }
}
