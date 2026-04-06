# Muhitga qarab settings ni tanlaydi
import os
from functools import lru_cache

from app.config.base import BaseAppSettings
from app.config.dev import DevSettings
from app.config.prod import ProdSettings


@lru_cache
def get_settings() -> BaseAppSettings:
    app_env = os.getenv("APP_ENV", "dev").lower()

    if app_env == "prod":
        return ProdSettings()

    return DevSettings()