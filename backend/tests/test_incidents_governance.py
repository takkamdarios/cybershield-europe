import os
from datetime import UTC, datetime, timedelta

os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("DEMO_ADMIN_PASSWORD", "lab-password")
os.environ.setdefault("USE_SEED_DATA", "true")

from fastapi.testclient import TestClient

from app.main import app
from app.services.governance import assess_deadlines, can_transition
from app.services.store import store

client = TestClient(app)


def _login(email: str = "soc@eurotrans.example") -> dict:
    response = client.post("/api/v1/auth/login", json={"email": email, "password": "lab-password"})
    assert response.status_code == 200, response.text
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def _reset_store() -> None:
    store.assets.clear()
    store.risks.clear()
    store.events.clear()
    store.alerts.clear()
    store.incidents.clear()
    store.assessments.clear()
    store.audit_log.clear()
    store._seeded = False


def test_nis2_deadline_math():
    awareness = datetime(2026, 12, 8, 10, 0, tzinfo=UTC)
    result = assess_deadlines("nis2", awareness, verification_date="2026-12-08")
    assert result.early_warning_deadline == awareness + timedelta(hours=24)
    assert result.notification_deadline == awareness + timedelta(hours=72)
    assert result.final_report_deadline == result.notification_deadline + timedelta(days=30)
    assert result.draft_only is True
    assert result.human_review_required is True


def test_incident_lifecycle_and_invalid_transition():
    _reset_store()
    headers = _login()
    listed = client.get("/api/v1/incidents", headers=headers)
    assert listed.status_code == 200
    assert any(i["incident_id"] == "inc-001" for i in listed.json())

    step = client.patch(
        "/api/v1/incidents/inc-001",
        headers=headers,
        json={"status": "investigating", "owner": "soc@eurotrans.example", "note": "triage started"},
    )
    assert step.status_code == 200
    assert step.json()["status"] == "investigating"

    bad = client.patch(
        "/api/v1/incidents/inc-001",
        headers=headers,
        json={"status": "resolved"},
    )
    assert bad.status_code == 400
    assert can_transition("investigating", "contained")


def test_alert_false_positive_and_metrics():
    _reset_store()
    headers = _login()
    alerts = client.get("/api/v1/alerts", headers=headers)
    assert alerts.status_code == 200
    assert len(alerts.json()) >= 2

    update = client.patch(
        "/api/v1/alerts/alert-001",
        headers=headers,
        json={"assignee": "soc@eurotrans.example", "status": "investigating", "note": "assigned"},
    )
    assert update.status_code == 200
    assert update.json()["status"] == "investigating"

    ciso = _login("ciso@eurotrans.example")
    metrics = client.get("/api/v1/metrics/ciso", headers=ciso)
    assert metrics.status_code == 200
    body = metrics.json()
    assert body["open_investigations"] >= 1
    assert body["open_incidents"] >= 1
    assert body["alerts_by_severity"]


def test_risk_accept_requires_justification():
    _reset_store()
    headers = _login("ciso@eurotrans.example")
    denied = client.patch(
        "/api/v1/risks/risk-003",
        headers=headers,
        json={"treatment": "accept"},
    )
    assert denied.status_code == 400
    ok = client.patch(
        "/api/v1/risks/risk-003",
        headers=headers,
        json={"treatment": "accept", "acceptance_justification": "Accepted by CISO for lab demo residual"},
    )
    assert ok.status_code == 200
    assert ok.json()["status"] == "accepted"


def test_governance_draft_not_transmitted():
    _reset_store()
    headers = _login("compliance@eurotrans.example")
    preview = client.post(
        "/api/v1/governance/deadlines/preview",
        headers=headers,
        json={"framework": "gdpr", "awareness_time": "2026-12-08T12:00:00Z"},
    )
    assert preview.status_code == 200
    assert preview.json()["draft_only"] is True

    created = client.post(
        "/api/v1/governance/assessments",
        headers=headers,
        json={
            "framework": "nis2",
            "title": "Draft assessment",
            "awareness_time": "2026-12-08T12:00:00Z",
            "findings": ["Human review required"],
            "owner": "compliance_officer",
        },
    )
    assert created.status_code == 201
    body = created.json()
    assert body["transmitted"] is False
    assert body["human_review_required"] is True
