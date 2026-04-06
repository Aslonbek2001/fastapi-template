# Development settings
from pydantic_settings import SettingsConfigDict
from app.config.base import BaseAppSettings

class DevSettings(BaseAppSettings):
    APP_ENV: str = "dev"
    DEBUG: bool = True

    LOG_LEVEL: str = "DEBUG"
    LOG_JSON: bool = False

    model_config = SettingsConfigDict(
        env_file=".env.dev",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True,
    )

    