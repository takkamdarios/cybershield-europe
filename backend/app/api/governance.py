from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import Principal, require_permission
from app.schemas.common import DeadlineAssessment, Framework, GovernanceAssessment, GovernanceAssessmentCreate
from app.services.governance import assess_deadlines
from app.services.store import store
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/governance", tags=["governance"])


class DeadlinePreviewRequest(BaseModel):
    framework: Framework
    awareness_time: datetime


@router.post("/deadlines/preview", response_model=DeadlineAssessment)
def preview_deadlines(
    body: DeadlinePreviewRequest,
    principal: Annotated[Principal, Depends(require_permission("governance:read"))],
) -> DeadlineAssessment:
    _ = principal
    return assess_deadlines(body.framework, body.awareness_time)


@router.get("/assessments", response_model=list[GovernanceAssessment])
def list_assessments(
    principal: Annotated[Principal, Depends(require_permission("governance:read"))],
) -> list[GovernanceAssessment]:
    store.ensure_seed()
    return [a for a in store.assessments.values() if a.organization_id == principal.organization_id]


@router.post("/assessments", response_model=GovernanceAssessment, status_code=status.HTTP_201_CREATED)
def create_assessment(
    body: GovernanceAssessmentCreate,
    principal: Annotated[Principal, Depends(require_permission("governance:read"))],
) -> GovernanceAssessment:
    """Create an internal draft assessment. Never transmits regulatory notices."""
    store.ensure_seed()
    # Compliance roles write via governance:read set for MVP; tighten with governance:write later
    if principal.role.value not in {
        "admin",
        "ciso",
        "compliance_officer",
        "dpo",
        "risk_manager",
        "internal_auditor",
    }:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient role for assessments")

    deadlines = assess_deadlines(body.framework, body.awareness_time)
    assessment = GovernanceAssessment(
        assessment_id=f"gov-{body.framework}-{uuid4().hex[:6]}",
        organization_id=principal.organization_id,
        framework=body.framework,
        title=body.title,
        status="draft",
        significant=body.significant,
        awareness_time=body.awareness_time,
        deadlines=deadlines,
        findings=body.findings,
        owner=body.owner,
        human_review_required=True,
        transmitted=False,
        simulated=True,
    )
    store.assessments[assessment.assessment_id] = assessment
    store.append_audit(
        action="governance.assessment.create",
        actor=principal.email,
        detail={"assessment_id": assessment.assessment_id, "transmitted": False},
    )
    return assessment
