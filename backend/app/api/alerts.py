from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.core.security import Principal, require_permission
from app.schemas.common import AlertUpdate, SecurityAlert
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
