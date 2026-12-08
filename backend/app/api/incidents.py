from datetime import UTC, datetime
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import Principal, require_permission
from app.schemas.common import Incident, IncidentCreate, IncidentUpdate
from app.services.governance import can_transition
from app.services.store import store

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.get("", response_model=list[Incident])
def list_incidents(
    principal: Annotated[Principal, Depends(require_permission("incidents:read"))],
) -> list[Incident]:
    store.ensure_seed()
    items = [i for i in store.incidents.values() if i.organization_id == principal.organization_id]
    return sorted(items, key=lambda i: i.detection_time, reverse=True)


@router.post("", response_model=Incident, status_code=status.HTTP_201_CREATED)
def create_incident(
    body: IncidentCreate,
    principal: Annotated[Principal, Depends(require_permission("incidents:write"))],
) -> Incident:
    store.ensure_seed()
    now = datetime.now(UTC)
    for asset_id in body.affected_asset_ids:
        if asset_id not in store.assets:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Unknown asset_id: {asset_id}")
    incident = Incident(
        incident_id=f"inc-{uuid4().hex[:8]}",
        organization_id=principal.organization_id,
        title=body.title,
        description=body.description,
        status="new",
        severity=body.severity,
        owner=body.owner or principal.email,
        affected_asset_ids=body.affected_asset_ids,
        alert_ids=body.alert_ids,
        impact=body.impact,
        evidence=[],
        remediation=None,
        reporting_assessment=None,
        detection_time=body.detection_time or now,
        awareness_time=body.awareness_time or now,
        closed_at=None,
        simulated=True,
    )
    store.incidents[incident.incident_id] = incident
    store.append_audit(
        action="incident.create",
        actor=principal.email,
        detail={"incident_id": incident.incident_id},
    )
    return incident


@router.get("/{incident_id}", response_model=Incident)
def get_incident(
    incident_id: str,
    principal: Annotated[Principal, Depends(require_permission("incidents:read"))],
) -> Incident:
    store.ensure_seed()
    incident = store.incidents.get(incident_id)
    if incident is None or incident.organization_id != principal.organization_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
    return incident


@router.patch("/{incident_id}", response_model=Incident)
def update_incident(
    incident_id: str,
    body: IncidentUpdate,
    principal: Annotated[Principal, Depends(require_permission("incidents:write"))],
) -> Incident:
    store.ensure_seed()
    incident = store.incidents.get(incident_id)
    if incident is None or incident.organization_id != principal.organization_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")

    data = incident.model_dump()
    if body.status is not None:
        if not can_transition(incident.status, body.status):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid transition {incident.status} → {body.status}",
            )
        data["status"] = body.status
        if body.status == "closed":
            data["closed_at"] = datetime.now(UTC)
    if body.owner is not None:
        data["owner"] = body.owner
    if body.impact is not None:
        data["impact"] = body.impact
    if body.evidence is not None:
        data["evidence"] = body.evidence
    if body.remediation is not None:
        data["remediation"] = body.remediation
    if body.reporting_assessment is not None:
        data["reporting_assessment"] = body.reporting_assessment

    updated = Incident(**data)
    store.incidents[incident_id] = updated
    store.append_audit(
        action="incident.update",
        actor=principal.email,
        detail={
            "incident_id": incident_id,
            "status": updated.status,
            "note": body.note,
        },
    )
    return updated
