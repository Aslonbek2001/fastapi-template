# Umumiy settings
from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseAppSettings(BaseSettings):
    APP_NAME: str = "AI RAG Platform"
    APP_VERSION: str = "0.1.0"
    APP_ENV: str = "dev"
    DEBUG: bool = False

    API_V1_PREFIX: str = "/api/v1"

    LOG_LEVEL: str = "INFO"
    LOG_JSON: bool = False

    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "app_db"
    DB_USER: str = "app_user"
    DB_PASSWORD: str = "app_password"

    # OLLAMA_BASE_URL: str = "http://localhost:11434"
    # EMBEDDING_MODEL: str = "nomic-embed-text"

    # CHROMA_HOST: str = "localhost"
    # CHROMA_PORT: int = 8001
    # CHROMA_COLLECTION_NAME: str = "documents"

    model_config = SettingsConfigDict(
        extra="ignore",
        case_sensitive=True,
    )

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )