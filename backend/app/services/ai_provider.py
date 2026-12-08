"""Configurable runtime AI provider abstraction (separate from Cursor Auto)."""

from __future__ import annotations

from dataclasses import dataclass

from app.core.config import Settings, get_settings


@dataclass
class AIResponse:
    provider: str
    model_id: str
    content: str
    simulated: bool


class AIProvider:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    def complete(self, prompt: str) -> AIResponse:
        provider = (self.settings.ai_provider or "mock").lower()
        # Treat model outputs as untrusted in callers.
        if provider == "mock" or not self.settings.ai_api_key:
            return AIResponse(
                provider="mock",
                model_id=self.settings.ai_model_id or "mock-deterministic",
                content=(
                    "MOCK ASSISTANT DRAFT — human review required. "
                    "Summarize authorized alerts, cite governance references, "
                    "and never execute configuration changes. "
                    f"Prompt length={len(prompt)}."
                ),
                simulated=True,
            )
        raise NotImplementedError(
            f"Provider '{provider}' requires authorized API credentials and is not enabled in this build"
        )
