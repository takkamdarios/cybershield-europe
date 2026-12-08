# TASKS — CyberShield Europe

Last updated: 2026-12-08 (Europe/Brussels)

## Current next step (resume here)

1. Merge feature/auth-soc-risk-complete after CI green.
2. Deploy kind/k3d with NetworkPolicies and run allow/deny connectivity matrix (OBJ-05).
3. Acquire UNSW-NB15 (or licensed equivalent) and train baseline model (OBJ-06).
4. Wire SQLAlchemy persistence to Compose Postgres.
5. Install Terraform CLI and run fmt/init/validate (OBJ-10).

## Just completed locally (pending publish)

- Merged PR #4 into develop
- Removed NEXT_PUBLIC_DEMO_PASSWORD; httpOnly cookie BFF login
- PBKDF2 hashed demo passwords
- Event to alert to incident E2E API tests (14 backend tests)
- Alert workbench + risk 5x5 matrix UI with working actions
- Startup/stop scripts; Playwright screenshots under docs/screenshots/
- README updated with live screenshots
- Real CyberShieldPublisher task installer (window-gated push)

## Blockers

- Terraform CLI missing on host
- Figma auth
- External AI API credits (mock works)
