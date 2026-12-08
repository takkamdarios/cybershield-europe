from datetime import UTC, datetime
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import Principal, require_permission
from app.schemas.common import Risk, RiskCreate
from app.services.store import store

router = APIRouter(prefix="/risks", tags=["risks"])


def _score(likelihood: int, impact: int) -> int:
    return likelihood * impact


@router.get("", response_model=list[Risk])
def list_risks(
    principal: Annotated[Principal, Depends(require_permission("risks:read"))],
) -> list[Risk]:
    store.ensure_seed()
    return [r for r in store.risks.values() if r.organization_id == principal.organization_id]


@router.post("", response_model=Risk, status_code=status.HTTP_201_CREATED)
def create_risk(
    body: RiskCreate,
    principal: Annotated[Principal, Depends(require_permission("risks:write"))],
) -> Risk:
    store.ensure_seed()
    if body.asset_id not in store.assets:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unknown asset_id")
    risk = Risk(
        risk_id=f"risk-{uuid4().hex[:8]}",
        organization_id=principal.organization_id,
        asset_id=body.asset_id,
        title=body.title,
        threat=body.threat,
        vulnerability=body.vulnerability,
        likelihood=body.likelihood,
        impact=body.impact,
        inherent_score=_score(body.likelihood, body.impact),
        residual_score=body.residual_score,
        existing_controls=body.existing_controls,
        owner=body.owner,
        treatment=body.treatment,
        due_date=body.due_date,
        status=body.status,
        evidence=body.evidence,
        simulated=True,
    )
    store.risks[risk.risk_id] = risk
    store.append_audit(
        action="risk.create",
        actor=principal.email,
        detail={"risk_id": risk.risk_id, "utc": datetime.now(UTC).isoformat()},
    )
    return risk


@router.get("/{risk_id}", response_model=Risk)
def get_risk(
    risk_id: str,
    principal: Annotated[Principal, Depends(require_permission("risks:read"))],
) -> Risk:
    store.ensure_seed()
    risk = store.risks.get(risk_id)
    if risk is None or risk.organization_id != principal.organization_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Risk not found")
    return risk
