import logging
import logging.config
from pathlib import Path

from app.config.loader import get_settings

settings = get_settings()

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)


def build_logging_config() -> dict:
    log_level = settings.LOG_LEVEL.upper()

    return {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "standard": {
                "format": "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            },
            "detailed": {
                "format": (
                    "%(asctime)s | %(levelname)s | %(name)s | "
                    "%(filename)s:%(lineno)d | %(message)s"
                ),
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "level": log_level,
                "formatter": "standard",
            },
            "file": {
                "class": "logging.handlers.RotatingFileHandler",
                "level": log_level,
                "formatter": "detailed",
                "filename": str(LOG_DIR / "app.log"),
                "maxBytes": 5 * 1024 * 1024,
                "backupCount": 3,
                "encoding": "utf-8",
            },
        },
        "root": {
            "level": log_level,
            "handlers": ["console", "file"],
        },
    }


def configure_logging() -> None:
    logging.config.dictConfig(build_logging_config())


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)