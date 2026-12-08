from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings
from app.core.security import Principal, require_permission
from app.schemas.common import MetricsSummary
from app.services.store import store

router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("/ciso", response_model=MetricsSummary)
def ciso_metrics(
    principal: Annotated[Principal, Depends(require_permission("risks:read"))],
    settings: Annotated[Settings, Depends(get_settings)],
) -> MetricsSummary:
    store.ensure_seed()
    now = datetime.now(UTC)
    risks = [r for r in store.risks.values() if r.organization_id == principal.organization_id]
    assets = [a for a in store.assets.values() if a.organization_id == principal.organization_id]
    critical = sum(1 for r in risks if r.residual_score >= 15 or r.impact >= 5)
    overdue = sum(
        1
        for r in risks
        if r.due_date is not None and r.due_date < now and r.status not in {"closed", "accepted"}
    )
    return MetricsSummary(
        organization_id=settings.organization_id,
        asset_count=len(assets),
        critical_risks=critical,
        overdue_treatments=overdue,
        open_investigations=0,  # alerts/incidents land in next phase
        source="seed",
        simulated=True,
    )
