# Architecture — CyberShield Europe

## Business context

EuroTrans Group (fictional) operates ~3,000 employees, ~150 applications, hybrid cloud/on-premises systems and suppliers. Security telemetry and governance evidence are fragmented. CyberShield Europe centralizes asset visibility, network events, alerts, incidents, risks, control evidence, remediation and executive reporting for defensive SOC and CISO workflows. Outputs support governance; they **never certify** compliance.

## High-level system view

```mermaid
flowchart TB
  subgraph users [Users]
    SOC[SOC Analyst]
    CISO[CISO / Risk]
    ENG[Network / DevSecOps]
  end

  subgraph ui [Frontend - Next.js]
    SOCUI[SOC Dashboard]
    TOPO[Topology]
    GOV[Governance / Risk]
  end

  subgraph api [Backend - FastAPI]
    AUTH[Auth + RBAC]
    ASSETS[Assets]
    SOCAPI[Events / Alerts / Incidents]
    RISK[Risk / Controls]
    AI[AI Provider Abstraction]
  end

  subgraph data [Data]
    PG[(PostgreSQL)]
    DS[Public detection datasets]
  end

  subgraph lab [Isolated lab]
    GW[Gateway net]
    APP[App net]
    MON[Monitoring]
    DBNET[Data net]
  end

  subgraph integ [Integrations]
    MCP[MCP Server]
    OTEL[OpenTelemetry]
    TF[Terraform Azure ref]
  end

  users --> ui --> api
  api --> PG
  api --> AI
  SOCAPI --> DS
  lab --> SOCAPI
  MCP --> api
  OTEL --> MON
```

## Reference network (documentation ranges)

These are **reference** CIDRs for lab design; the local cluster may remap to avoid conflicts.

| Zone | CIDR | Role |
|------|------|------|
| Gateway | 10.50.1.0/24 | Ingress, reverse proxy, edge controls |
| Application | 10.50.2.0/24 | Application services |
| Monitoring | 10.50.3.0/24 | Prometheus, Grafana, collectors |
| Data | 10.50.4.0/24 | PostgreSQL and private data services |

Parent: `10.50.0.0/16`. Default-deny NetworkPolicies with explicit allowed paths.

## Trust boundaries

1. Browser → Frontend (public UI, no secrets)
2. Frontend → API (JWT/session, RBAC)
3. API → Database (private network only)
4. MCP / AI → read/summarize/draft tools only
5. Lab traffic → synthetic or authorized capture; never external scanning

## Runtime AI vs Cursor development model

Cursor Auto is used for development assistance. Application runtime AI uses a configurable provider (`mock`, Grok/xAI, OpenAI-compatible, Ollama) with budgets/timeouts. Cursor subscription does **not** imply external API credits.
