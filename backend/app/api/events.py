from datetime import UTC, datetime
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import Principal, require_permission
from app.schemas.common import NetworkEvent, NetworkEventCreate, SecurityAlert
from app.services.store import store

router = APIRouter(prefix="/events", tags=["events"])


@router.get("", response_model=list[NetworkEvent])
def list_events(
    principal: Annotated[Principal, Depends(require_permission("alerts:read"))],
) -> list[NetworkEvent]:
    store.ensure_seed()
    items = [e for e in store.events.values() if e.organization_id == principal.organization_id]
    return sorted(items, key=lambda e: e.utc_timestamp, reverse=True)


@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
def ingest_event(
    body: NetworkEventCreate,
    principal: Annotated[Principal, Depends(require_permission("alerts:write"))],
) -> dict:
    store.ensure_seed()
    if body.asset_id and body.asset_id not in store.assets:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unknown asset_id")
    now = datetime.now(UTC)
    event = NetworkEvent(
        event_id=f"evt-{uuid4().hex[:10]}",
        organization_id=principal.organization_id,
        utc_timestamp=now,
        source=body.source,
        destination=body.destination,
        protocol=body.protocol,
        asset_id=body.asset_id,
        event_type=body.event_type,
        severity=body.severity,
        detection_source=body.detection_source,
        observation_kind=body.observation_kind,
        metadata=body.metadata,
        simulated=True,
    )
    store.events[event.event_id] = event
    store.append_audit(
        action="event.ingest",
        actor=principal.email,
        detail={"event_id": event.event_id, "observation_kind": event.observation_kind},
    )
    alert = None
    if body.create_alert:
        alert = SecurityAlert(
            alert_id=f"alert-{uuid4().hex[:8]}",
            organization_id=principal.organization_id,
            title=body.alert_title or f"Detected {body.event_type} ({body.source}→{body.destination})",
            severity=body.severity,
            status="new",
            asset_id=body.asset_id,
            event_ids=[event.event_id],
            assignee=None,
            notes=[],
            false_positive=False,
            detection_source=body.detection_source,
            observation_kind=body.observation_kind,
            created_at=now,
            updated_at=now,
            simulated=True,
        )
        store.alerts[alert.alert_id] = alert
        store.append_audit(
            action="alert.create",
            actor=principal.email,
            detail={"alert_id": alert.alert_id, "from_event": event.event_id},
        )
    return {"event": event, "alert": alert}


@router.get("/{event_id}", response_model=NetworkEvent)
def get_event(
    event_id: str,
    principal: Annotated[Principal, Depends(require_permission("alerts:read"))],
) -> NetworkEvent:
    store.ensure_seed()
    event = store.events.get(event_id)
    if event is None or event.organization_id != principal.organization_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
    return event
