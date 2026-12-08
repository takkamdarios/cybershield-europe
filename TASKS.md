# TASKS — CyberShield Europe

Last updated: 2026-12-08 (Europe/Brussels)

## Current next step (resume here)

1. Start Docker Desktop; bring up `docker compose` Postgres + API and record health evidence.
2. Capture sanitized SOC / CISO / risk screenshots into `docs/screenshots/`.
3. Begin network-lab Phase B scaffolding (NetworkPolicy manifests + access-matrix test harness).
4. Verify official CyFun/NIS2 pages in more detail for governance module fields.

## In progress (Dec 8–13 window)

- [x] Public repository created (`takkamdarios/cybershield-europe`)
- [x] Project layout, license, security policy, objective tracker stubs
- [x] Backend FastAPI: health, assets, risk register, audit stub (in-memory seed)
- [x] Frontend Next.js: design tokens, SOC/CISO/assets/risks/topology shells
- [x] CI workflow (backend pytest + frontend build)
- [x] Private Windows publishing controller (outside this repo)
- [x] Architecture + product requirements docs
- [x] Learning note for FastAPI + Next.js slice
- [ ] Docker Compose verified running (Docker Desktop was stopped)
- [ ] First authentic UI screenshots

## Blocked / needs manual action

- **Editor model:** confirm **Auto** (Cost/classic Auto if available) is selected in Cursor; agent cannot change the picker.
- **Grok usage dashboard:** https://grok.com/dashboard requires interactive login — usage not verified by agent.
- **Terraform CLI:** not installed on host (defer Objective 10 tooling install).
- **WSL2 docker-desktop:** stopped — start before container/K8s verification.
- **Figma:** real design verification pending approved Figma MCP or manual export.

## Do not do yet

- Paid Azure `terraform apply` / destroy
- Public exposure of lab services
- Purchasing external AI API credits
- Launching additional Cursor agents without authorization
