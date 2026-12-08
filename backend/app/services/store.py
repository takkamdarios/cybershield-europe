"""In-memory store for the first vertical slice.

Replaced by PostgreSQL/SQLAlchemy persistence in a later increment.
All seeded records are explicitly marked simulated=True.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from threading import Lock

from app.core.config import get_settings
from app.schemas.common import Asset, GovernanceAssessment, Incident, NetworkEvent, Risk, SecurityAlert
from app.services.governance import assess_deadlines


class MemoryStore:
    def __init__(self) -> None:
        self._lock = Lock()
        self.assets: dict[str, Asset] = {}
        self.risks: dict[str, Risk] = {}
        self.events: dict[str, NetworkEvent] = {}
        self.alerts: dict[str, SecurityAlert] = {}
        self.incidents: dict[str, Incident] = {}
        self.assessments: dict[str, GovernanceAssessment] = {}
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
            events = [
                NetworkEvent(
                    event_id="evt-replay-001",
                    organization_id=org,
                    utc_timestamp=now - timedelta(hours=3),
                    source="10.50.2.20",
                    destination="10.50.4.40",
                    protocol="TCP/5432",
                    asset_id="asset-db-core",
                    event_type="db_connection_burst",
                    severity="medium",
                    detection_source="lab-flow-replay",
                    observation_kind="replay",
                    metadata={"note": "held-out replay sample for SOC demo"},
                    simulated=True,
                ),
                NetworkEvent(
                    event_id="evt-synth-002",
                    organization_id=org,
                    utc_timestamp=now - timedelta(hours=1),
                    source="10.50.1.10",
                    destination="10.50.2.20",
                    protocol="TCP/443",
                    asset_id="asset-app-freight",
                    event_type="tls_handshake",
                    severity="info",
                    detection_source="synthetic-generator",
                    observation_kind="synthetic",
                    simulated=True,
                ),
            ]
            alerts = [
                SecurityAlert(
                    alert_id="alert-001",
                    organization_id=org,
                    title="Unusual DB connection burst toward core-postgres",
                    severity="high",
                    status="new",
                    asset_id="asset-db-core",
                    event_ids=["evt-replay-001"],
                    assignee=None,
                    notes=[],
                    false_positive=False,
                    detection_source="lab-flow-replay",
                    observation_kind="replay",
                    created_at=now - timedelta(hours=3),
                    updated_at=now - timedelta(hours=3),
                    simulated=True,
                ),
                SecurityAlert(
                    alert_id="alert-002",
                    organization_id=org,
                    title="Routine TLS handshake volume (baseline)",
                    severity="info",
                    status="false_positive",
                    asset_id="asset-app-freight",
                    event_ids=["evt-synth-002"],
                    assignee="soc@eurotrans.example",
                    notes=["Labeled false positive — baseline traffic"],
                    false_positive=True,
                    detection_source="synthetic-generator",
                    observation_kind="synthetic",
                    created_at=now - timedelta(hours=1),
                    updated_at=now - timedelta(minutes=30),
                    simulated=True,
                ),
            ]
            incidents = [
                Incident(
                    incident_id="inc-001",
                    organization_id=org,
                    title="Suspected lateral movement attempt toward data tier",
                    description=(
                        "Replay of held-out lab event produced alert-001. Investigate authorized "
                        "app→db path versus anomalous burst."
                    ),
                    status="new",
                    severity="high",
                    owner=None,
                    affected_asset_ids=["asset-db-core", "asset-app-freight"],
                    alert_ids=["alert-001"],
                    impact="Potential availability/confidentiality impact on freight booking data store",
                    evidence=["evt-replay-001"],
                    remediation=None,
                    reporting_assessment="Pending human significance review (NIS2/GDPR distinct)",
                    detection_time=now - timedelta(hours=3),
                    awareness_time=now - timedelta(hours=2),
                    closed_at=None,
                    simulated=True,
                ),
            ]
            nis2 = assess_deadlines("nis2", now - timedelta(hours=2))
            assessments = [
                GovernanceAssessment(
                    assessment_id="gov-nis2-001",
                    organization_id=org,
                    framework="nis2",
                    title="Draft NIS2 significance assessment for inc-001",
                    status="draft",
                    significant=None,
                    awareness_time=now - timedelta(hours=2),
                    deadlines=nis2,
                    findings=["Alert linked to private data tier", "Human review required before any notice"],
                    owner="compliance_officer",
                    human_review_required=True,
                    transmitted=False,
                    simulated=True,
                ),
            ]
            self.assets = {a.asset_id: a for a in assets}
            self.risks = {r.risk_id: r for r in risks}
            self.events = {e.event_id: e for e in events}
            self.alerts = {a.alert_id: a for a in alerts}
            self.incidents = {i.incident_id: i for i in incidents}
            self.assessments = {g.assessment_id: g for g in assessments}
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
