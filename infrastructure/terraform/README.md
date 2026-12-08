# Optional Azure reference Terraform

Cost-conscious modular reference for CyberShield Europe lab networking concepts.

## Modules

- `modules/resource_group`
- `modules/network` (VNet + subnets aligned to gateway/app/monitoring/data)
- Root `main.tf` wires modules with secure variable defaults

## Safe commands

```powershell
cd infrastructure/terraform
terraform fmt -check
terraform init -backend=false
terraform validate
# terraform plan   # only with authorized credentials; no apply without approval
```

Do **not** commit `*.tfstate` or real `*.tfvars`.
