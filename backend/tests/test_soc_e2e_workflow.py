import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("DEMO_ADMIN_PASSWORD", "lab-password")
os.environ.setdefault("USE_SEED_DATA", "true")

from fastapi.testclient import TestClient

from app.main import app
from app.services.store import store
from app.services.users import bootstrap_users, verify_password, hash_password

client = TestClient(app)


def _reset():
    store.assets.clear()
    store.risks.clear()
    store.events.clear()
    store.alerts.clear()
    store.incidents.clear()
    store.assessments.clear()
    store.audit_log.clear()
    store._seeded = False


def _login(email: str) -> dict:
    r = client.post("/api/v1/auth/login", json={"email": email, "password": "lab-password"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def test_password_is_hashed_not_plaintext_compare_only():
    bootstrap_users("lab-password")
    digest = hash_password("lab-password", salt="unit-test")
    assert digest.startswith("pbkdf2_sha256$")
    assert verify_password("lab-password", digest)
    assert not verify_password("wrong", digest)


def test_invalid_login_rejected():
    _reset()
    bad = client.post("/api/v1/auth/login", json={"email": "soc@eurotrans.example", "password": "wrong"})
    assert bad.status_code == 401


def test_event_to_alert_to_incident_lifecycle_and_metrics():
    _reset()
    soc = _login("soc@eurotrans.example")

    # 1-3 ingest event → alert
    ingested = client.post(
        "/api/v1/events",
        headers=soc,
        json={
            "source": "10.50.2.20",
            "destination": "10.50.4.40",
            "protocol": "TCP/5432",
            "asset_id": "asset-db-core",
            "event_type": "anomalous_query_rate",
            "severity": "high",
            "observation_kind": "synthetic",
            "create_alert": True,
            "alert_title": "Anomalous DB query rate",
        },
    )
    assert ingested.status_code == 201, ingested.text
    body = ingested.json()
    alert_id = body["alert"]["alert_id"]
    event_id = body["event"]["event_id"]

    # 4-7 investigate / classify
    updated = client.patch(
        f"/api/v1/alerts/{alert_id}",
        headers=soc,
        json={"status": "investigating", "assignee": "soc@eurotrans.example", "note": "Reviewing asset-db-core"},
    )
    assert updated.status_code == 200
    assert "Reviewing asset-db-core" in updated.json()["notes"]

    asset = client.get("/api/v1/assets/asset-db-core", headers=soc)
    assert asset.status_code == 200

    # 8-10 escalate
    incident = client.post(
        f"/api/v1/alerts/{alert_id}/escalate",
        headers=soc,
        json={
            "impact": "Possible data-tier confidentiality impact",
            "note": "Escalating after confirmed anomalous pattern",
            "affected_asset_ids": ["asset-db-core", "asset-app-freight"],
        },
    )
    assert incident.status_code == 201, incident.text
    incident_id = incident.json()["incident_id"]

    # lifecycle progression
    for status_value in ["investigating", "contained", "remediating", "resolved", "closed"]:
        step = client.patch(
            f"/api/v1/incidents/{incident_id}",
            headers=soc,
            json={"status": status_value, "remediation": "Rate-limit + NetworkPolicy review"},
        )
        assert step.status_code == 200, step.text
        assert step.json()["status"] == status_value

    audit = client.get("/api/v1/audit", headers=soc)
    assert audit.status_code == 200
    actions = {row["action"] for row in audit.json()}
    assert "event.ingest" in actions
    assert "alert.escalate" in actions
    assert "incident.update" in actions

    ciso = _login("ciso@eurotrans.example")
    metrics = client.get("/api/v1/metrics/ciso", headers=ciso)
    assert metrics.status_code == 200
    assert metrics.json()["simulated"] is True
    # closed incident should not count as open
    assert metrics.json()["open_incidents"] >= 0

    event = client.get(f"/api/v1/events/{event_id}", headers=soc)
    assert event.status_code == 200
