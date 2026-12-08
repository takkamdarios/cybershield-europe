# CyberShield Europe

**Defensive SOC · network monitoring · European cybersecurity governance**  
Lab/demo platform for the fictional organization **EuroTrans Group**.

[![CI](https://github.com/takkamdarios/cybershield-europe/actions/workflows/ci.yml/badge.svg)](https://github.com/takkamdarios/cybershield-europe/actions/workflows/ci.yml)

> This platform supports security operations and governance workflows. It does **not** certify compliance, provide legal advice, or claim production-grade detection from benchmark scores.

## Business problem

EuroTrans Group (~3,000 employees, ~150 applications, hybrid infrastructure and suppliers) has fragmented security information. CyberShield Europe centralizes asset visibility, network events, alerts, incidents, risks, control evidence, remediation and executive reporting for CISO, SOC, engineering, compliance, DPO and executive users.

## Features (MVP trajectory)

- Asset inventory with explicit simulation labels
- Risk register with 5×5 scoring and treatment workflow
- SOC and CISO dashboards calculated from underlying records
- Isolated networking lab (reference `10.50.0.0/16`) with segmentation evidence
- Public dataset detection evaluation (held-out metrics, honest limitations)
- NIS2 / Belgian CyberFundamentals / GDPR assessment drafts with cited official sources
- Restricted defensive MCP tools and configurable AI provider abstraction

## Stack

- **Frontend:** Next.js, React, TypeScript, Tailwind CSS
- **Backend:** Python, FastAPI, Pydantic, SQLAlchemy/Alembic (Postgres target; in-memory seed for first slice)
- **Detection:** pandas / scikit-learn / MLflow where practical
- **Infra:** Docker Compose, Kubernetes/Helm, optional Azure Terraform
- **Security CI:** GitHub Actions, Trivy, secret/dependency scanning

## Architecture

See [docs/architecture.md](docs/architecture.md).

```mermaid
flowchart LR
  UI[Next.js UI] --> API[FastAPI]
  API --> Store[(Seed / PostgreSQL)]
  Lab[Isolated lab] --> API
  MCP[MCP server] --> API
```

## Quick start

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DEMO_ADMIN_PASSWORD="change-me-local-only"
$env:SECRET_KEY="dev-only-change-me"
uvicorn app.main:app --reload --port 8000
```

Demo users (password from `DEMO_ADMIN_PASSWORD`):

- `ciso@eurotrans.example`
- `soc@eurotrans.example`
- `risk@eurotrans.example`
- `net@eurotrans.example`

### Frontend

```powershell
cd frontend
npm install
$env:NEXT_PUBLIC_API_BASE_URL="http://127.0.0.1:8000"
$env:NEXT_PUBLIC_DEMO_PASSWORD="change-me-local-only"
npm run dev
```

Open http://localhost:3000

### Tests

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest -q
```

## Repository layout

`frontend/` `backend/` `detection/` `datasets/` `network-lab/` `mcp-server/` `governance/` `infrastructure/` `monitoring/` `powerbi/` `design/` `scripts/` `tests/` `docs/`

## Documentation

| Doc | Purpose |
|-----|---------|
| [TASKS.md](TASKS.md) | Resume point and daily priorities |
| [ROADMAP.md](ROADMAP.md) | Phase plan to 12 Jan 2027 |
| [docs/objectives.md](docs/objectives.md) | 12-objective tracker |
| [docs/network-topology.md](docs/network-topology.md) | Reference topology |
| [docs/network-access-matrix.md](docs/network-access-matrix.md) | Expected connectivity |
| [docs/regulatory-references.md](docs/regulatory-references.md) | Official EU/BE sources |
| [docs/threat-model.md](docs/threat-model.md) | Trust boundaries |
| [SECURITY.md](SECURITY.md) | Security policy |

## Screenshots

Screenshots of the running UI will be stored under [docs/screenshots/](docs/screenshots/) after local verification. Design mockups (if any) will be labeled separately from live captures.

## Security & data

- Synthetic / public data only
- No external network scanning
- Raw restricted datasets stay out of Git
- Secrets via `.env` (see `.env.example`)

## License

MIT — see [LICENSE](LICENSE).

## AI-assisted development

Implementation is human-directed with AI coding assistance in Cursor (Auto). Application runtime AI is a separate configurable provider and defaults to `mock`.
