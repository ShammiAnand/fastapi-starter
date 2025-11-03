from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore", case_sensitive=False
    )

    app_name: str = "FastAPI Starter"
    environment: Literal["development", "staging", "production"] = "development"
    debug: bool = False

    database_url: str = "postgresql://postgres:postgres@localhost:5432/fastapi_starter"
    database_echo: bool = False

    secret_key: str = "your-secret-key-change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    @property
    def is_production(self) -> bool:
        return self.environment == "production"


settings = Settings()
