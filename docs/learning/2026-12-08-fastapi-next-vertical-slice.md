# Learning note — FastAPI + Next.js vertical slice (2026-12-08)

## What each technology does

- **FastAPI**: Python web framework that generates OpenAPI docs and uses Pydantic for request/response validation.
- **Pydantic Settings**: Loads configuration from environment variables with typed defaults.
- **JWT (python-jose)**: Stateless bearer tokens carrying role and organization claims for RBAC.
- **Next.js App Router**: Server components fetch API data on the server for the SOC/CISO pages.
- **Tailwind CSS**: Utility-first styling with project design tokens (navy/charcoal, blue accent, severity colors).

## Why used here

FastAPI gives a clear path to authenticated JSON APIs with tests via `TestClient`. Next.js provides a professional UI shell quickly while keeping TypeScript strictness. In-memory seed data unblocks demos before PostgreSQL persistence lands.

## Where it appears

- Backend entry: `backend/app/main.py`
- RBAC: `backend/app/core/rbac.py`, `backend/app/core/security.py`
- Seed store: `backend/app/services/store.py`
- UI shell: `frontend/src/components/AppShell.tsx`
- API client: `frontend/src/lib/api.ts`

## How components communicate

Browser → Next.js server component → `fetch` to FastAPI `/api/v1/*` with demo login token → in-memory store.

## Test & troubleshoot

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest -q
uvicorn app.main:app --port 8000
```

If the UI shows “API unavailable”, confirm CORS `FRONTEND_ORIGIN` and matching demo password.

## Alternatives

Django/DRF or NestJS for the API; Remix or plain React SPA for the UI. FastAPI was chosen for ML/data science adjacency and OpenAPI clarity.

## Interview questions

1. How do you enforce RBAC on the server if the UI hides buttons?
2. Why mark seeded assets as `simulated=True`?
3. What is the difference between Cursor’s coding model and the app’s AI provider?

## Small exercise

Add a `GET /api/v1/audit` endpoint that returns the in-memory audit log to users with `risks:write`, and show the last five entries on the CISO page.
