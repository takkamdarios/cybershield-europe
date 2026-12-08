# Network topology (reference)

**Important:** Ranges below are **reference design** for the CyberShield Europe isolated lab. They are not a claim that the local developer cluster currently assigns these addresses.

## Addressing plan

| Zone | CIDR | Gateway role | Example services |
|------|------|--------------|------------------|
| Parent | 10.50.0.0/16 | — | Lab supernet |
| Gateway | 10.50.1.0/24 | Edge / reverse proxy | lab-gateway `10.50.1.10` |
| Application | 10.50.2.0/24 | App tier | freight-booking-api `10.50.2.20` |
| Monitoring | 10.50.3.0/24 | Observability | prometheus `10.50.3.30` |
| Data | 10.50.4.0/24 | Private data | core-postgres `10.50.4.40` |

If these ranges conflict with a local environment, remap and update the access matrix accordingly.

## Segmentation intent

- Default deny between namespaces/zones where the CNI enforces NetworkPolicy
- Explicit allow: gateway → app (HTTPS), app → data (Postgres), monitoring scrape paths
- Deny: direct external → data; app → gateway management; broad east-west

## Status

| Item | State |
|------|-------|
| Documentation ranges | Defined |
| Compose network names (`cs-gateway`, `cs-data`) | Scaffolded |
| Kubernetes NetworkPolicies + connectivity tests | Planned Phase B |
| Live topology visualization | Stub UI; interactive graph planned |

## Observation types

Distinguish in evidence: **live lab observation**, **replay**, and **synthetic seeded asset**.
