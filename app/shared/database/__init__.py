# Vazifasi:

# DB connection (engine)
# session management
# Base model
# dependency (FastAPI uchun)

from app.shared.database.session import SessionLocal, engine
from app.shared.database.deps import get_db

__all__ = ["SessionLocal", "engine", "get_db"]