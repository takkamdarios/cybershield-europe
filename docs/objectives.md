# Objective tracker

Verification rule: an objective counts only when acceptance criteria are implemented, running where applicable, tested and evidenced.

| # | Objective | Mandatory | Status | Evidence | Blockers |
|---|-----------|-----------|--------|----------|----------|
| 1 | Public repository, README, CI, publishing automation | Yes | **Partial** | Public repo; CI green; publisher dry-run + task; Dependabot/PR template added | Screenshots + documented Obj1 closure |
| 2 | Professional UI + verified Figma | No | Partial | SOC/incidents/governance pages | Figma + screenshots |
| 3 | Auth, RBAC, asset inventory | No* | Partial | JWT/RBAC tested | Postgres persistence |
| 4 | Isolated network lab + topology | Yes | Partial | Topology UI + K8s policies + Compose | Live connectivity evidence |
| 5 | Segmentation positive/negative tests | Yes | Partial | NetworkPolicies authored | Runtime allow/deny tests |
| 6 | Public dataset + model evaluation | Yes | Not started | — | Dataset license/download |
| 7 | SOC alert + incident lifecycle | Yes | **Partial** | APIs + tests + UI | E2E demo evidence/screenshots |
| 8 | CISO risk register + treatment | Yes | **Partial** | Treatment PATCH + accept rule tested | Full UI treatment actions |
| 9 | NIS2 / CyFun / GDPR workflows + references | Yes | **Partial** | Deadline engine + drafts API/UI | Deeper CyFun control evidence |
| 10 | Terraform definitions validate | No | Partial | Modules present | Terraform CLI validate |
| 11 | Docker + local Kubernetes tested | Yes | Partial | Engine running; Compose in progress | Verified health + K8s deploy |
| 12 | Defensive AI + genuine MCP + evidence | No | Partial | MCP server + mock AI + unit tests | Live AgentSphere integration |

\* Objective 3 is not in the mandatory core list but is required for usable demos.

**Score:** 0/12 verified complete · **Mandatory core complete:** 0/8 · Progress is real but not yet evidenced as complete.
