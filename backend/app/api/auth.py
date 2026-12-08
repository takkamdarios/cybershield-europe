from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from app.core.config import Settings, get_settings
from app.core.security import Principal, create_access_token, get_current_principal
from app.schemas.common import LoginRequest, TokenResponse
from app.services.users import authenticate, bootstrap_users, get_user

router = APIRouter(prefix="/auth", tags=["auth"])


class MeResponse(BaseModel):
    email: str
    role: str
    organization_id: str
    display_name: str


@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest, settings: Annotated[Settings, Depends(get_settings)]) -> TokenResponse:
    bootstrap_users(settings.demo_admin_password)
    user = authenticate(body.email, body.password)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token(
        subject=user.email,
        email=user.email,
        role=user.role,
        organization_id=settings.organization_id,
        settings=settings,
    )
    return TokenResponse(access_token=token, role=user.role.value, organization_id=settings.organization_id)


@router.get("/me", response_model=MeResponse)
def me(
    principal: Annotated[Principal, Depends(get_current_principal)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> MeResponse:
    bootstrap_users(settings.demo_admin_password)
    user = get_user(principal.email)
    return MeResponse(
        email=principal.email,
        role=principal.role.value,
        organization_id=principal.organization_id,
        display_name=user.display_name if user else principal.email,
    )
