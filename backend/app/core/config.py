from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_env: str = "development"
    database_url: str = "postgresql+psycopg://skillgraph:skillgraph@localhost:5432/skillgraph"
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:8080"]
    secret_key: str = "development-only-change-this-secret"
    access_token_minutes: int = 60
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"
    anthropic_api_key: str | None = None
    anthropic_model: str = "claude-3-5-haiku-latest"

settings = Settings()
