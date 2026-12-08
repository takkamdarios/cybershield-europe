from contextlib import asynccontextmanager
from datetime import UTC, datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import __version__
from app.api import alerts, assets, audit, auth, events, governance, incidents, metrics, risks
from app.core.config import get_settings
from app.schemas.common import HealthResponse
from app.services.users import bootstrap_users

settings = get_settings()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    bootstrap_users(settings.demo_admin_password)
    yield


app = FastAPI(
    title=settings.app_name,
    version=__version__,
    description="Defensive SOC, network monitoring and European cybersecurity governance API (lab/demo).",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin, "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(auth.router, prefix="/api/v1")
app.include_router(assets.router, prefix="/api/v1")
app.include_router(risks.router, prefix="/api/v1")
app.include_router(events.router, prefix="/api/v1")
app.include_router(alerts.router, prefix="/api/v1")
app.include_router(incidents.router, prefix="/api/v1")
app.include_router(governance.router, prefix="/api/v1")
app.include_router(audit.router, prefix="/api/v1")
app.include_router(metrics.router, prefix="/api/v1")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        service=settings.app_name,
        organization_id=settings.organization_id,
        utc_timestamp=datetime.now(UTC),
        version=__version__,
    )


@app.get("/api/v1/health", response_model=HealthResponse)
def api_health() -> HealthResponse:
    return health()
