from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import Principal, require_permission
from app.schemas.common import NetworkEvent
from app.services.store import store

router = APIRouter(prefix="/events", tags=["events"])


@router.get("", response_model=list[NetworkEvent])
def list_events(
    principal: Annotated[Principal, Depends(require_permission("alerts:read"))],
) -> list[NetworkEvent]:
    store.ensure_seed()
    items = [e for e in store.events.values() if e.organization_id == principal.organization_id]
    return sorted(items, key=lambda e: e.utc_timestamp, reverse=True)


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
