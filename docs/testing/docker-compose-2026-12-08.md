# Docker Compose verification — 2026-12-08

## Command

```powershell
docker compose up --build -d
docker compose ps
Invoke-RestMethod http://127.0.0.1:8000/health
```

## Result

| Service | Status | Notes |
|---------|--------|-------|
| `db` (postgres:16-alpine) | healthy | On internal `cs-data` network; not published publicly |
| `api` (project2-api) | healthy | `0.0.0.0:8000->8000/tcp` |

Health JSON: `status=ok`, `organization_id=eurotrans-group`, `version=0.1.0`.

## Limitations

- API still uses in-memory seed store; `DATABASE_URL` is set but not yet wired through SQLAlchemy.
- Frontend not included in Compose yet.
