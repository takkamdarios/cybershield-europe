# ADR 0001 — Initial stack and first vertical slice

## Status

Accepted — 2026-12-08

## Context

Need a defendable MVP path to 12 Jan 2027 covering SOC, networking lab, detection and European governance without cloning commercial SIEM products.

## Decision

- Next.js + FastAPI + PostgreSQL (in-memory seed for slice 1)
- Explicit `simulated` flags on seed data
- Configurable AI provider with `mock` default
- Private publishing controller outside the public repo

## Consequences

- Fast demos and tests without Docker Desktop initially
- Must migrate store to SQLAlchemy/Postgres before claiming persistence
- UI depends on API availability for live metrics
