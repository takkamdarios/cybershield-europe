# Requirements traceability matrix — CyberShield Europe

Project identified from workspace: **CyberShield Europe** (`takkamdarios/cybershield-europe`).  
Deadline: 12 January 2027 23:59 Europe/Brussels. Target ≥ 10/12 objectives; mandatory core: 1, 4, 5, 6, 7, 8, 9, 11.

Sources recovered: README, TASKS, ROADMAP, SECURITY, product-requirements, architecture, objectives, Cursor rules, GitHub issues/milestones, commit `11e8b54`, master development prompt (session).  
**Not recovered as a checked-in file:** full private master prompt text (kept out of Git by design). Requirements below are reconstructed from public project docs + that session brief.

Status values: `not_started` | `partial` | `implemented` | `verified` | `blocked`.

| ID | Business objective | Priority | Status | Source files | Tests | Evidence | Dependencies | Problems / acceptance |
|----|--------------------|----------|--------|--------------|-------|----------|--------------|------------------------|
| OBJ-01 | Public repo, README, CI, publishing automation | Mandatory | partial | README.md, `.github/workflows/ci.yml`, private `~\.cybershield-publisher` | CI green on main/develop | Public repo; CI success runs | GitHub auth | Close when Dependabot/PR template + documented publisher evidence; Obj1 issue open |
| OBJ-02 | Professional UI + verified Figma | High | partial | `frontend/src/**` | frontend build | Shell UI only | Figma MCP/manual | No Figma verification; no live screenshots |
| OBJ-03 | Auth, RBAC, asset inventory | High | partial | `backend/app/core/security.py`, `rbac.py`, `api/auth.py`, `api/assets.py` | `test_health_assets_risks.py` | JWT + seeded assets | Postgres (issue #2) | In-memory only; demo password shared |
| OBJ-04 | Isolated network lab + topology | Mandatory | partial | `docs/network-topology.md`, `frontend/.../topology`, `docker-compose.yml` | — | Docs + stub UI | Docker Desktop | No running lab pods |
| OBJ-05 | Segmentation positive/negative tests | Mandatory | not_started | `docs/network-access-matrix.md` | — | Template only | OBJ-04 | Actual expected/actual matrix empty |
| OBJ-06 | Public dataset + detection model eval | Mandatory | not_started | `detection/`, `datasets/` | — | — | License verify, download | Raw data must stay out of Git |
| OBJ-07 | SOC alert + incident lifecycle | Mandatory | partial→in progress | SOC page stub | — | — | OBJ-03 | Alerts/incidents APIs missing at audit start |
| OBJ-08 | CISO risk register + treatment | Mandatory | partial | `api/risks.py`, risks/CISO pages | list/create + RBAC | Seed risks + metrics | OBJ-03 | No treatment update workflow/approval |
| OBJ-09 | NIS2 / CyFun / GDPR workflows + refs | Mandatory | partial | `docs/regulatory-references.md` | — | URL register | Official BE verify | No assessment APIs/UI/deadline engine |
| OBJ-10 | Terraform validate | Medium | not_started | `infrastructure/` README | — | — | Terraform CLI | CLI missing on host |
| OBJ-11 | Docker + local Kubernetes tested | Mandatory | partial | `Dockerfile`, `docker-compose.yml` | — | Files exist | Docker Desktop path/WSL stopped | Not run-verified |
| OBJ-12 | Defensive AI + genuine MCP | Medium | not_started | `mcp-server/README.md` | — | — | Auth for MCP | No server implementation |
| REQ-NET | Reference 10.50.0.0/16 zones documented | High | implemented | network-topology.md | — | Docs | — | Lab remap if conflicts |
| REQ-SIM | Label simulated/seeded/replay data | Critical | partial | schemas `simulated` | tests assert simulated | Seed flags | — | Must extend to alerts/incidents |
| REQ-COMP | Never certify compliance; drafts + human review | Critical | partial | SECURITY, regulatory docs | — | Copy exists | OBJ-09 | Enforce in assessment APIs |
| REQ-DEF | Defensive scope only; no external scan | Critical | implemented (policy) | SECURITY.md, rules | — | Policy | — | Keep lab isolated |
| REQ-AI | Configurable AI provider + mock | High | not_started | `.env.example` | — | Config placeholders | API keys optional | No provider abstraction code |
| REQ-INT | AgentSphere / DataPulse interfaces | Low | not_started | — | — | — | Auth contracts | Planned |
| REQ-EVID | Screenshots of SOC/topology/incident/risk/CISO | High | not_started | `docs/screenshots/` | — | — | Running UI | Playwright pending |
| REQ-MON | Prometheus/Grafana/OTel monitoring | Medium | not_started | `monitoring/` | — | — | Lab | — |
| REQ-SUP | Supplier / BCP modules | Low | not_started | — | — | — | Core MVP | Deferred after core |

## Objective completion formula

`verified_completed / 12 * 100`. Partial work does **not** count as completed.
