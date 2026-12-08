import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("DEMO_ADMIN_PASSWORD", "lab-password")
os.environ.setdefault("USE_SEED_DATA", "true")

from fastapi.testclient import TestClient

from app.main import app
from app.services.store import store

client = TestClient(app)


def _login(email: str = "ciso@eurotrans.example") -> str:
    response = client.post("/api/v1/auth/login", json={"email": email, "password": "lab-password"})
    assert response.status_code == 200, response.text
    return response.json()["access_token"]


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["organization_id"] == "eurotrans-group"


def test_assets_require_auth():
    assert client.get("/api/v1/assets").status_code == 401


def test_list_assets_and_risks():
    store.assets.clear()
    store.risks.clear()
    store.events.clear()
    store.alerts.clear()
    store.incidents.clear()
    store.assessments.clear()
    store._seeded = False
    token = _login()
    headers = {"Authorization": f"Bearer {token}"}
    assets = client.get("/api/v1/assets", headers=headers)
    assert assets.status_code == 200
    data = assets.json()
    assert len(data) >= 4
    assert all(item["simulated"] is True for item in data)

    risks = client.get("/api/v1/risks", headers=headers)
    assert risks.status_code == 200
    assert len(risks.json()) >= 3


def test_rbac_soc_cannot_write_risk():
    store.assets.clear()
    store.risks.clear()
    store.events.clear()
    store.alerts.clear()
    store.incidents.clear()
    store.assessments.clear()
    store._seeded = False
    token = _login("soc@eurotrans.example")
    headers = {"Authorization": f"Bearer {token}"}
    # seed via assets read as ciso first
    ciso = {"Authorization": f"Bearer {_login()}"}
    assert client.get("/api/v1/assets", headers=ciso).status_code == 200
    response = client.post(
        "/api/v1/risks",
        headers=headers,
        json={
            "asset_id": "asset-gw-01",
            "title": "Should be forbidden",
            "threat": "t",
            "vulnerability": "v",
            "likelihood": 2,
            "impact": 2,
            "residual_score": 4,
            "owner": "soc",
        },
    )
    assert response.status_code == 403


def test_ciso_metrics_from_records():
    store.assets.clear()
    store.risks.clear()
    store.events.clear()
    store.alerts.clear()
    store.incidents.clear()
    store.assessments.clear()
    store._seeded = False
    token = _login()
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/api/v1/metrics/ciso", headers=headers)
    assert response.status_code == 200
    body = response.json()
    assert body["asset_count"] >= 1
    assert body["simulated"] is True
    assert body["overdue_treatments"] >= 1
    assert body["open_investigations"] >= 1
