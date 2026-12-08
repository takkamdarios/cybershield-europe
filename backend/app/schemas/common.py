from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


Severity = Literal["info", "low", "medium", "high", "critical"]
Environment = Literal["lab", "development", "staging", "production-sim"]
AssetStatus = Literal["unknown", "healthy", "degraded", "critical", "retired"]
RiskStatus = Literal["identified", "assessed", "treating", "accepted", "closed"]
Treatment = Literal["mitigate", "avoid", "transfer", "accept"]


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"
    service: str
    organization_id: str
    utc_timestamp: datetime
    version: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    organization_id: str


class LoginRequest(BaseModel):
    email: str
    password: str


class Asset(BaseModel):
    asset_id: str
    organization_id: str
    name: str
    asset_type: str
    environment: Environment
    owner: str
    ip_or_service_id: str | None = None
    status: AssetStatus = "unknown"
    criticality: Severity = "medium"
    tags: list[str] = Field(default_factory=list)
    simulated: bool = True
    notes: str | None = None


class Risk(BaseModel):
    risk_id: str
    organization_id: str
    asset_id: str
    title: str
    threat: str
    vulnerability: str
    likelihood: int = Field(ge=1, le=5)
    impact: int = Field(ge=1, le=5)
    inherent_score: int
    residual_score: int
    existing_controls: list[str] = Field(default_factory=list)
    owner: str
    treatment: Treatment
    due_date: datetime | None = None
    status: RiskStatus
    evidence: str | None = None
    simulated: bool = True


class RiskCreate(BaseModel):
    asset_id: str
    title: str
    threat: str
    vulnerability: str
    likelihood: int = Field(ge=1, le=5)
    impact: int = Field(ge=1, le=5)
    residual_score: int = Field(ge=1, le=25)
    existing_controls: list[str] = Field(default_factory=list)
    owner: str
    treatment: Treatment = "mitigate"
    due_date: datetime | None = None
    status: RiskStatus = "identified"
    evidence: str | None = None


class MetricsSummary(BaseModel):
    organization_id: str
    asset_count: int
    critical_risks: int
    overdue_treatments: int
    open_investigations: int
    open_incidents: int = 0
    alerts_by_severity: dict[str, int] = Field(default_factory=dict)
    source: Literal["seed", "database"]
    simulated: bool = True


AlertStatus = Literal["new", "investigating", "closed", "false_positive"]
IncidentStatus = Literal[
    "new",
    "investigating",
    "contained",
    "remediating",
    "resolved",
    "closed",
]
ObservationKind = Literal["live_lab", "replay", "synthetic"]
Framework = Literal["nis2", "cyfun", "gdpr"]


class NetworkEvent(BaseModel):
    event_id: str
    organization_id: str
    utc_timestamp: datetime
    source: str
    destination: str
    protocol: str
    asset_id: str | None = None
    event_type: str
    severity: Severity
    detection_source: str
    observation_kind: ObservationKind = "synthetic"
    metadata: dict[str, str] = Field(default_factory=dict)
    simulated: bool = True


class NetworkEventCreate(BaseModel):
    source: str
    destination: str
    protocol: str
    asset_id: str | None = None
    event_type: str
    severity: Severity = "medium"
    detection_source: str = "manual-ingest"
    observation_kind: ObservationKind = "synthetic"
    metadata: dict[str, str] = Field(default_factory=dict)
    create_alert: bool = True
    alert_title: str | None = None


class SecurityAlert(BaseModel):
    alert_id: str
    organization_id: str
    title: str
    severity: Severity
    status: AlertStatus
    asset_id: str | None = None
    event_ids: list[str] = Field(default_factory=list)
    assignee: str | None = None
    notes: list[str] = Field(default_factory=list)
    false_positive: bool = False
    detection_source: str
    observation_kind: ObservationKind = "synthetic"
    created_at: datetime
    updated_at: datetime
    simulated: bool = True


class AlertUpdate(BaseModel):
    status: AlertStatus | None = None
    assignee: str | None = None
    note: str | None = None
    false_positive: bool | None = None


class Incident(BaseModel):
    incident_id: str
    organization_id: str
    title: str
    description: str
    status: IncidentStatus
    severity: Severity
    owner: str | None = None
    affected_asset_ids: list[str] = Field(default_factory=list)
    alert_ids: list[str] = Field(default_factory=list)
    impact: str | None = None
    evidence: list[str] = Field(default_factory=list)
    remediation: str | None = None
    reporting_assessment: str | None = None
    detection_time: datetime
    awareness_time: datetime
    closed_at: datetime | None = None
    simulated: bool = True


class IncidentCreate(BaseModel):
    title: str
    description: str
    severity: Severity = "medium"
    owner: str | None = None
    affected_asset_ids: list[str] = Field(default_factory=list)
    alert_ids: list[str] = Field(default_factory=list)
    impact: str | None = None
    detection_time: datetime | None = None
    awareness_time: datetime | None = None


class IncidentUpdate(BaseModel):
    status: IncidentStatus | None = None
    owner: str | None = None
    impact: str | None = None
    evidence: list[str] | None = None
    remediation: str | None = None
    reporting_assessment: str | None = None
    note: str | None = None


class RiskUpdate(BaseModel):
    treatment: Treatment | None = None
    status: RiskStatus | None = None
    residual_score: int | None = Field(default=None, ge=1, le=25)
    evidence: str | None = None
    acceptance_justification: str | None = None
    due_date: datetime | None = None


class DeadlineAssessment(BaseModel):
    framework: Framework
    awareness_time: datetime
    early_warning_deadline: datetime | None = None
    notification_deadline: datetime | None = None
    final_report_deadline: datetime | None = None
    human_review_required: bool = True
    draft_only: bool = True
    notes: str
    reference_urls: list[str] = Field(default_factory=list)
    verification_date: str
    simulated: bool = True


class GovernanceAssessment(BaseModel):
    assessment_id: str
    organization_id: str
    framework: Framework
    title: str
    status: Literal["draft", "in_review", "approved_internal"] = "draft"
    significant: bool | None = None
    awareness_time: datetime
    deadlines: DeadlineAssessment
    findings: list[str] = Field(default_factory=list)
    owner: str
    human_review_required: bool = True
    transmitted: bool = False
    simulated: bool = True


class GovernanceAssessmentCreate(BaseModel):
    framework: Framework
    title: str
    awareness_time: datetime
    significant: bool | None = None
    findings: list[str] = Field(default_factory=list)
    owner: str

