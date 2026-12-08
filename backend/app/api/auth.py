from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.config import Settings, get_settings
from app.core.rbac import Role
from app.core.security import create_access_token
from app.schemas.common import LoginRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])

# Local demo users — synthetic only. Passwords compared against settings/demo map.
_DEMO_USERS = {
    "ciso@eurotrans.example": Role.CISO,
    "soc@eurotrans.example": Role.SOC_ANALYST,
    "risk@eurotrans.example": Role.RISK_MANAGER,
    "net@eurotrans.example": Role.NETWORK_ENGINEER,
    "compliance@eurotrans.example": Role.COMPLIANCE_OFFICER,
    "dpo@eurotrans.example": Role.DPO,
}


@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest, settings: Annotated[Settings, Depends(get_settings)]) -> TokenResponse:
    role = _DEMO_USERS.get(body.email.lower())
    expected = settings.demo_admin_password
    # Accept demo password for all seeded personas in local lab
    if role is None or body.password != expected:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token(
        subject=body.email.lower(),
        email=body.email.lower(),
        role=role,
        organization_id=settings.organization_id,
        settings=settings,
    )
    return TokenResponse(access_token=token, role=role.value, organization_id=settings.organization_id)
