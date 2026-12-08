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
    source: Literal["seed", "database"]
    simulated: bool = True
