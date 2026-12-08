from datetime import UTC, datetime
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field

from app.core.security import Principal, require_permission
from app.schemas.common import AlertUpdate, Incident, SecurityAlert, Severity
from app.services.store import store

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.get("", response_model=list[SecurityAlert])
def list_alerts(
    principal: Annotated[Principal, Depends(require_permission("alerts:read"))],
    severity: str | None = Query(default=None),
    status_filter: str | None = Query(default=None, alias="status"),
) -> list[SecurityAlert]:
    store.ensure_seed()
    items = [a for a in store.alerts.values() if a.organization_id == principal.organization_id]
    if severity:
        items = [a for a in items if a.severity == severity]
    if status_filter:
        items = [a for a in items if a.status == status_filter]
    return sorted(items, key=lambda a: a.created_at, reverse=True)


@router.get("/{alert_id}", response_model=SecurityAlert)
def get_alert(
    alert_id: str,
    principal: Annotated[Principal, Depends(require_permission("alerts:read"))],
) -> SecurityAlert:
    store.ensure_seed()
    alert = store.alerts.get(alert_id)
    if alert is None or alert.organization_id != principal.organization_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alert not found")
    return alert


@router.patch("/{alert_id}", response_model=SecurityAlert)
def update_alert(
    alert_id: str,
    body: AlertUpdate,
    principal: Annotated[Principal, Depends(require_permission("alerts:write"))],
) -> SecurityAlert:
    store.ensure_seed()
    alert = store.alerts.get(alert_id)
    if alert is None or alert.organization_id != principal.organization_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alert not found")

    data = alert.model_dump()
    if body.status is not None:
        data["status"] = body.status
    if body.assignee is not None:
        data["assignee"] = body.assignee
    if body.false_positive is not None:
        data["false_positive"] = body.false_positive
        if body.false_positive:
            data["status"] = "false_positive"
    if body.note:
        data["notes"] = [*data.get("notes", []), body.note]
    data["updated_at"] = datetime.now(UTC)
    updated = SecurityAlert(**data)
    store.alerts[alert_id] = updated
    store.append_audit(
        action="alert.update",
        actor=principal.email,
        detail={"alert_id": alert_id, "status": updated.status},
    )
    return updated


class EscalateRequest(BaseModel):
    title: str | None = None
    severity: Severity | None = None
    owner: str | None = None
    impact: str | None = None
    note: str | None = None
    affected_asset_ids: list[str] = Field(default_factory=list)


@router.post("/{alert_id}/escalate", response_model=Incident, status_code=status.HTTP_201_CREATED)
def escalate_alert(
    alert_id: str,
    body: EscalateRequest,
    principal: Annotated[Principal, Depends(require_permission("incidents:write"))],
) -> Incident:
    store.ensure_seed()
    alert = store.alerts.get(alert_id)
    if alert is None or alert.organization_id != principal.organization_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alert not found")

    now = datetime.now(UTC)
    asset_ids = body.affected_asset_ids or ([alert.asset_id] if alert.asset_id else [])
    for asset_id in asset_ids:
        if asset_id not in store.assets:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Unknown asset_id: {asset_id}")

    incident = Incident(
        incident_id=f"inc-{uuid4().hex[:8]}",
        organization_id=principal.organization_id,
        title=body.title or f"Incident from {alert.alert_id}: {alert.title}",
        description=f"Escalated from alert {alert.alert_id}. Events: {', '.join(alert.event_ids)}",
        status="new",
        severity=body.severity or alert.severity,
        owner=body.owner or principal.email,
        affected_asset_ids=asset_ids,
        alert_ids=[alert.alert_id],
        impact=body.impact,
        evidence=list(alert.event_ids),
        remediation=None,
        reporting_assessment="Pending human review — draft only",
        detection_time=alert.created_at,
        awareness_time=now,
        closed_at=None,
        simulated=True,
    )
    store.incidents[incident.incident_id] = incident

    alert_data = alert.model_dump()
    alert_data["status"] = "investigating"
    alert_data["assignee"] = body.owner or principal.email
    notes = list(alert_data.get("notes") or [])
    if body.note:
        notes.append(body.note)
    notes.append(f"Escalated to {incident.incident_id}")
    alert_data["notes"] = notes
    alert_data["updated_at"] = now
    store.alerts[alert_id] = SecurityAlert(**alert_data)

    store.append_audit(
        action="alert.escalate",
        actor=principal.email,
        detail={"alert_id": alert_id, "incident_id": incident.incident_id},
    )
    return incident
