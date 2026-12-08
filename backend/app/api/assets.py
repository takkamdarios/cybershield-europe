from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security import Principal, require_permission
from app.schemas.common import Asset
from app.services.store import store

router = APIRouter(prefix="/assets", tags=["assets"])


@router.get("", response_model=list[Asset])
def list_assets(
    principal: Annotated[Principal, Depends(require_permission("assets:read"))],
) -> list[Asset]:
    store.ensure_seed()
    return [
        a
        for a in store.assets.values()
        if a.organization_id == principal.organization_id
    ]


@router.get("/{asset_id}", response_model=Asset)
def get_asset(
    asset_id: str,
    principal: Annotated[Principal, Depends(require_permission("assets:read"))],
) -> Asset:
    store.ensure_seed()
    asset = store.assets.get(asset_id)
    if asset is None or asset.organization_id != principal.organization_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Asset not found")
    return asset
