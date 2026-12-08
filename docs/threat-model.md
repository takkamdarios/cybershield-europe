# Threat model (initial)

## Assets to protect

- Lab credentials and API secrets
- Seeded and ingested security telemetry (may contain sensitive-looking synthetic fields)
- Governance drafts and audit logs
- Model artifacts and evaluation reports

## Trust boundaries

1. Unauthenticated Internet → Frontend
2. Frontend → API (JWT)
3. API → Database (private network)
4. Operator workstation → Git / CI
5. MCP client → MCP server → API (authorized tools only)

## Key threats & mitigations

| Threat | Mitigation |
|--------|------------|
| Secret leakage in Git | `.gitignore`, gitleaks in CI, `.env.example` only |
| Privilege escalation via API | Server-side RBAC tests |
| Prompt/tool injection via logs | Treat logs/model I/O as untrusted; no autonomous destructive tools |
| Accidental public DB exposure | Internal Compose network; NetworkPolicy default deny |
| Over-claiming compliance | UI copy + docs: drafts only, human review |

## Out of scope attacks

Offensive exploitation of third-party systems is prohibited. Lab tests stay inside personal isolated environments.
