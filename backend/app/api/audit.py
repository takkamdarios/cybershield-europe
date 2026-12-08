from typing import Annotated, Any

from fastapi import APIRouter, Depends

from app.core.security import Principal, require_permission
from app.services.store import store

router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("", response_model=list[dict[str, Any]])
def list_audit(
    principal: Annotated[Principal, Depends(require_permission("incidents:read"))],
) -> list[dict[str, Any]]:
    store.ensure_seed()
    # Return newest first; filter by org is implicit via single-tenant demo store
    _ = principal
    return list(reversed(store.audit_log[-200:]))
