# Project audit — CyberShield Europe

**Audit date:** 2026-12-08 (Europe/Brussels)  
**Auditor:** Autonomous Cursor agent (session)  
**Baseline commit:** `11e8b54`  
**Repo:** https://github.com/takkamdarios/cybershield-europe (PUBLIC, owner `takkamdarios`)

## Executive summary

The project has a credible Phase A foundation (public repo, CI green, FastAPI RBAC seed slice, Next.js shells, private publisher). It is **not** portfolio-ready: mandatory SOC incident lifecycle, network lab verification, detection ML, governance workflows, Docker/K8s runtime proof, MCP/AI, and screenshots are missing or incomplete. **Verified objective completion: 0/12 (0%).**

## Functional audit

| Finding | Severity | Notes |
|---------|----------|-------|
| SOC dashboard shows inventory/risk metrics only; no alerts/events/investigations workflow | Critical | OBJ-07 |
| No incident lifecycle (New→…→Closed) | Critical | OBJ-07 |
| Topology page is static cards, not interactive graph | High | OBJ-04 |
| Risk create API exists; no treatment update / acceptance approval UI | High | OBJ-08 |
| No NIS2/GDPR assessment forms or deadline calculations | High | OBJ-09 |
| Frontend demo login embeds shared password via env | Medium | Lab-only; document clearly |
| Metrics `open_investigations` hard-coded 0 | Medium | Until alerts exist |
| No screenshots in README | High | REQ-EVID |
| Empty states OK when API down; warning banners present | Low | Positive |

## Technical audit

| Finding | Severity | Notes |
|---------|----------|-------|
| In-memory store; no SQLAlchemy models/Alembic | High | Issue #2 |
| No structured audit API for consumers | Medium | append_audit only |
| AI provider abstraction declared in `.env.example` only | High | REQ-AI |
| Frontend server components re-login on every fetch | Medium | Acceptable for demo; inefficient |
| passlib/bcrypt unused after simplified login | Low | Dead dependency path |
| No Playwright e2e yet | High | |

## Infrastructure audit

| Finding | Severity | Notes |
|---------|----------|-------|
| Docker Desktop WSL distro **Stopped**; Compose not run-verified | Critical | OBJ-11 |
| Dockerfile + compose exist with healthchecks; data network `internal: true` | Medium | Good intent, unverified |
| No Kubernetes manifests / Helm chart content | High | OBJ-04/05/11 |
| No Terraform modules | High | OBJ-10 |
| Terraform CLI not on PATH | Medium | Blocker for validate |
| monitoring/ empty | Medium | |

## Security audit

| Finding | Severity | Notes |
|---------|----------|-------|
| Defensive policy documented; scope OK | — | Positive |
| JWT secret default weak for prod | Medium | Dev default; must not ship as prod |
| Demo password shared across personas | Medium | Lab OK if labeled |
| No gitleaks/Trivy/Dependabot yet | High | CI gap |
| RBAC enforced server-side for assets/risks | — | Positive (tested) |
| MCP tools not implemented (no over-permission risk yet) | — | |

## GitHub audit

| Finding | Severity | Notes |
|---------|----------|-------|
| Public repo correct name/owner/origin | — | Verified |
| CI success on main + develop | — | Verified 2026-12-08 |
| Branches main/develop exist | — | |
| Issues #1–#3 + milestones Phase A–C | — | |
| No PR template / Dependabot / code scanning | Medium | |
| No open PRs | — | |
| Topics null | Low | Should set topics |
| Branch protection unknown/likely absent on free plan | Medium | Document limitation |
| Private publisher status/dry-run + scheduled task registered | — | Outside repo |

## Priority backlog (post-audit)

1. **Critical:** SOC alerts + incident lifecycle (API, tests, UI)
2. **Critical:** Docker runtime verification when engine available
3. **High:** Governance deadline engine + assessment drafts
4. **High:** Risk treatment workflow
5. **High:** K8s NetworkPolicy scaffolds + access-matrix harness
6. **High:** CI security scans + PR template + Dependabot
7. **High:** Screenshots via Playwright when stack runs
8. **Medium:** Postgres persistence
9. **Medium:** Detection dataset pipeline
10. **Medium:** MCP + AI provider mock
11. **Medium:** Terraform modules + CLI install
12. **Low:** Supplier/BCP, topics, polish

## Verification commands run during audit

- `gh repo view` → PUBLIC cybershield-europe
- `gh run list` → CI success
- `wsl -l -v` → docker-desktop Stopped
- Local pytest previously: 5 passed (bootstrap)
