from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    app_name: str = "CyberShield Europe"
    organization_id: str = "eurotrans-group"
    organization_name: str = "EuroTrans Group"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    frontend_origin: str = "http://localhost:3000"
    secret_key: str = "dev-only-change-me"
    access_token_expire_minutes: int = 60
    database_url: str = "sqlite+pysqlite:///:memory:"
    demo_admin_email: str = "ciso@eurotrans.example"
    demo_admin_password: str = "change-me-local-only"
    ai_provider: str = "mock"
    ai_api_base_url: str = ""
    ai_api_key: str = ""
    ai_model_id: str = ""
    ai_timeout_seconds: int = 30
    ai_max_tokens: int = 1024
    ai_daily_budget_usd: float = 0.0
    mcp_enabled: bool = True
    mcp_require_auth: bool = True
    use_seed_data: bool = True


@lru_cache
def get_settings() -> Settings:
    return Settings()
