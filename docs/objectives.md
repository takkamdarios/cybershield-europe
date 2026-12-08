# Objective tracker

Verification rule: an objective counts only when acceptance criteria are implemented, running where applicable, tested and evidenced.

| # | Objective | Mandatory | Status | Evidence | Blockers |
|---|-----------|-----------|--------|----------|----------|
| 1 | Public repository, README, CI, publishing automation | Yes | **Partial** | Public repo + README + CI + local publisher dry-run | Task Scheduler install + one real auto-publish still pending |
| 2 | Professional UI + verified Figma | No | Partial | Next.js shell built | Figma verification + screenshots needed |
| 3 | Auth, RBAC, asset inventory | No* | **Partial** | JWT login, RBAC tests, seeded assets | Postgres persistence pending |
| 4 | Isolated network lab + topology | Yes | Partial | Docs + topology stub UI | Running lab pending |
| 5 | Segmentation positive/negative tests | Yes | Not started | Matrix template | Lab required |
| 6 | Public dataset + model evaluation | Yes | Not started | — | Dataset license verify |
| 7 | SOC alert + incident lifecycle | Yes | Not started | SOC shell only | — |
| 8 | CISO risk register + treatment | Yes | **Partial** | Risk API + UI + metrics from records | Treatment workflow + evidence tests |
| 9 | NIS2 / CyFun / GDPR workflows + references | Yes | Partial | Reference register stub | Workflow UI + deeper BE verify |
| 10 | Terraform definitions validate | No | Not started | — | Terraform CLI missing |
| 11 | Docker + local Kubernetes tested | Yes | Partial | Compose + Dockerfile present | Docker Desktop stopped |
| 12 | Defensive AI + genuine MCP + evidence | No | Not started | MCP README | — |

\* Objective 3 is not in the mandatory core list but is required for usable demos.

**Score:** 0/12 complete · **Mandatory core complete:** 0/8 · **Forecast:** Phase A scaffolding on track; lab/detection remain critical path.
