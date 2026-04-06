# Engine + session factory.
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config.loader import get_settings

settings = get_settings()

engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,        # dev’da query log chiqadi
    pool_pre_ping=True,         # connection tekshiradi
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)