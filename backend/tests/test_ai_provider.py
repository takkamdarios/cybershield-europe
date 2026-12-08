import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("AI_PROVIDER", "mock")

from app.services.ai_provider import AIProvider


def test_mock_provider_deterministic():
    response = AIProvider().complete("Summarize alert-001")
    assert response.provider == "mock"
    assert response.simulated is True
    assert "human review" in response.content.lower()
