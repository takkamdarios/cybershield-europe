# Network access matrix

Expected connectivity for the isolated lab. Fill **Actual** after Phase B connectivity tests.

| Source | Destination | Protocol | Expected | Actual | Evidence |
|--------|-------------|----------|----------|--------|----------|
| External test client | gateway:443/8000 | TCP | Allow (lab ingress) | Pending | — |
| gateway | app:8000/8080 | TCP | Allow | Pending | — |
| app | data:5432 | TCP | Allow | Pending | — |
| app | monitoring:9090 | TCP | Deny (unless scrape reverse) | Pending | — |
| monitoring | app:metrics | TCP | Allow (scrape) | Pending | — |
| monitoring | data:5432 | TCP | Deny | Pending | — |
| External | data:5432 | TCP | Deny | Pending | — |
| app | app (other ns) | TCP | Deny default | Pending | — |

## Test method (planned)

1. Deploy lab with NetworkPolicies.
2. From authorized pods, `wget`/`curl`/`nc` positive paths.
3. Confirm negative paths fail (timeout/reset).
4. Capture sanitized logs/screenshots under `docs/testing/`.

## Restart / recovery

Document pod restart and service recovery during Phase B; database must remain non-public.
