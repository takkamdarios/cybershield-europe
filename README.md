# CyberShield Europe

**Defensive SOC · network monitoring · European cybersecurity governance**  
Lab/demo platform for the fictional organization **EuroTrans Group**.

[![CI](https://github.com/takkamdarios/cybershield-europe/actions/workflows/ci.yml/badge.svg)](https://github.com/takkamdarios/cybershield-europe/actions/workflows/ci.yml)

> Supports security operations and governance workflows. Does **not** certify compliance or claim production-grade detection from benchmark scores.

## Business problem

EuroTrans Group (~3,000 employees, ~150 applications, hybrid infrastructure and suppliers) has fragmented security information. CyberShield Europe centralizes asset visibility, network events, alerts, incidents, risks, control evidence, remediation and executive reporting.

## Target users

CISO, SOC analyst, network/cloud engineer, DevSecOps, application owner, risk manager, compliance officer, DPO, internal auditor, CIO and executives.

## Working capabilities (verified in lab)

- Server-side login (httpOnly cookie via Next.js BFF); PBKDF2 password hashes on API
- RBAC-protected asset inventory, alerts, incidents, risks and governance drafts
- SOC workflow: event ingest → alert → investigate/notes → escalate → incident lifecycle → audit
- CISO risk register with 5×5 matrix, create risk, mitigate/accept treatments
- Docker Compose: Postgres + API health verified
- Restricted MCP tool server + mock AI provider (offline)

## Screenshots (live application)

![Login](docs/screenshots/01-login.png)

![SOC dashboard](docs/screenshots/02-soc-dashboard.png)

![Alert investigation](docs/screenshots/03-alerts.png)

![Incidents](docs/screenshots/04-incidents.png)

![CISO dashboard](docs/screenshots/05-ciso.png)

![Risk register / matrix](docs/screenshots/06-risks.png)

![Governance drafts](docs/screenshots/07-governance.png)

![Topology](docs/screenshots/08-topology.png)

![Assets](docs/screenshots/09-assets.png)

## Stack

Next.js · React · TypeScript · Tailwind · FastAPI · Pydantic · Docker Compose · Kubernetes manifests · optional Azure Terraform · MCP

## Architecture

```mermaid
flowchart LR
  Browser --> NextBFF[Next.js BFF + httpOnly cookie]
  NextBFF --> API[FastAPI RBAC API]
  API --> Store[(Seed store / Postgres planned)]
  MCP[MCP tools] --> API
```

## Quick start (recommended)

```powershell
# Terminal 1 — API + Postgres
cd D:\Project\Project2
docker compose up -d --build

# Terminal 2 — UI
cd D:\Project\Project2\frontend
$env:API_BASE_URL="http://127.0.0.1:8000"
npm run dev
```

Or: `.\scripts\start-dev.ps1` then open http://localhost:3000 (or the port Next prints).

Sign in with a lab persona (password comes from API env `DEMO_ADMIN_PASSWORD`, default in Compose: `change-me-local-only`):

- `ciso@eurotrans.example`
- `soc@eurotrans.example`
- `risk@eurotrans.example`
- `compliance@eurotrans.example`

**Never** put the demo password in `NEXT_PUBLIC_*` variables.

### Screenshots

```powershell
# with UI running
cd frontend
$env:APP_BASE_URL="http://127.0.0.1:3000"
$env:DEMO_ADMIN_PASSWORD="change-me-local-only"
node scripts/capture-screenshots.mjs
```

### Tests

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
$env:DEMO_ADMIN_PASSWORD="lab-password"
pytest -q
```

## Known limitations

- Application data currently uses an in-memory seed store (Postgres container is up; SQLAlchemy persistence still pending)
- NetworkPolicy / kind deploy and UNSW-NB15 detection pipeline not yet runtime-verified
- Terraform modules exist; host CLI validation pending
- Runtime AI is mock unless external API credentials are configured
- Figma verification pending

## Documentation

| Doc | Purpose |
|-----|---------|
| [TASKS.md](TASKS.md) | Next executable tasks |
| [docs/objectives.md](docs/objectives.md) | Objective tracker |
| [docs/testing/docker-compose-2026-12-08.md](docs/testing/docker-compose-2026-12-08.md) | Compose evidence |
| [SECURITY.md](SECURITY.md) | Security policy |

## License

MIT — see [LICENSE](LICENSE).
