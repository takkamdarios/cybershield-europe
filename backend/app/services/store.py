"""In-memory store for the first vertical slice.

Replaced by PostgreSQL/SQLAlchemy persistence in a later increment.
All seeded records are explicitly marked simulated=True.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from threading import Lock

from app.core.config import get_settings
from app.schemas.common import Asset, Risk


class MemoryStore:
    def __init__(self) -> None:
        self._lock = Lock()
        self.assets: dict[str, Asset] = {}
        self.risks: dict[str, Risk] = {}
        self.audit_log: list[dict] = []
        self._seeded = False

    def ensure_seed(self) -> None:
        settings = get_settings()
        if self._seeded or not settings.use_seed_data:
            return
        with self._lock:
            if self._seeded:
                return
            org = settings.organization_id
            assets = [
                Asset(
                    asset_id="asset-gw-01",
                    organization_id=org,
                    name="lab-gateway",
                    asset_type="gateway",
                    environment="lab",
                    owner="network_engineer",
                    ip_or_service_id="10.50.1.10",
                    status="healthy",
                    criticality="high",
                    tags=["reference-topology", "gateway"],
                    simulated=True,
                    notes="Reference lab gateway — not production infrastructure.",
                ),
                Asset(
                    asset_id="asset-app-freight",
                    organization_id=org,
                    name="freight-booking-api",
                    asset_type="application",
                    environment="lab",
                    owner="application_owner",
                    ip_or_service_id="10.50.2.20",
                    status="healthy",
                    criticality="critical",
                    tags=["business-critical", "app-tier"],
                    simulated=True,
                ),
                Asset(
                    asset_id="asset-db-core",
                    organization_id=org,
                    name="core-postgres",
                    asset_type="database",
                    environment="lab",
                    owner="devsecops",
                    ip_or_service_id="10.50.4.40",
                    status="healthy",
                    criticality="critical",
                    tags=["private-data", "default-deny"],
                    simulated=True,
                ),
                Asset(
                    asset_id="asset-mon-prom",
                    organization_id=org,
                    name="prometheus",
                    asset_type="monitoring",
                    environment="lab",
                    owner="devsecops",
                    ip_or_service_id="10.50.3.30",
                    status="healthy",
                    criticality="medium",
                    tags=["monitoring"],
                    simulated=True,
                ),
            ]
            now = datetime.now(UTC)
            risks = [
                Risk(
                    risk_id="risk-001",
                    organization_id=org,
                    asset_id="asset-app-freight",
                    title="Unpatched dependency in freight API image",
                    threat="Exploitation of known CVE in transitive library",
                    vulnerability="Container image lagging behind patched base",
                    likelihood=3,
                    impact=4,
                    inherent_score=12,
                    residual_score=8,
                    existing_controls=["weekly Trivy scan", "GH dependency alerts"],
                    owner="devsecops",
                    treatment="mitigate",
                    due_date=now + timedelta(days=14),
                    status="treating",
                    evidence="CI Trivy report (lab)",
                    simulated=True,
                ),
                Risk(
                    risk_id="risk-002",
                    organization_id=org,
                    asset_id="asset-db-core",
                    title="Overly broad DB network exposure if NetworkPolicy missing",
                    threat="Lateral movement from compromised app pod",
                    vulnerability="Missing default-deny policy in misconfigured cluster",
                    likelihood=2,
                    impact=5,
                    inherent_score=10,
                    residual_score=4,
                    existing_controls=["NetworkPolicy templates", "private Service"],
                    owner="network_engineer",
                    treatment="mitigate",
                    due_date=now - timedelta(days=2),
                    status="assessed",
                    evidence="Pending segmentation test evidence",
                    simulated=True,
                ),
                Risk(
                    risk_id="risk-003",
                    organization_id=org,
                    asset_id="asset-gw-01",
                    title="TLS certificate renewal process undocumented",
                    threat="Service disruption / insecure fallback",
                    vulnerability="Manual renewal without runbook",
                    likelihood=2,
                    impact=3,
                    inherent_score=6,
                    residual_score=6,
                    existing_controls=["calendar reminder"],
                    owner="network_engineer",
                    treatment="mitigate",
                    due_date=now + timedelta(days=30),
                    status="identified",
                    evidence=None,
                    simulated=True,
                ),
            ]
            self.assets = {a.asset_id: a for a in assets}
            self.risks = {r.risk_id: r for r in risks}
            self._seeded = True

    def append_audit(self, action: str, actor: str, detail: dict) -> None:
        with self._lock:
            self.audit_log.append(
                {
                    "utc_timestamp": datetime.now(UTC).isoformat(),
                    "action": action,
                    "actor": actor,
                    "detail": detail,
                }
            )


store = MemoryStore()
