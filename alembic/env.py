from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context

# App imports
from app.config.loader import get_settings
from app.shared.database.base import Base

# ❗ MUHIM: model import qilish (autogenerate uchun)
# Har yangi model qo‘shganda shu yerga import qilasiz
# Misol:
# from app.modules.documents.infrastructure.db.models.document import Document


# Alembic config object
config = context.config

# Logging config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Settings yuklash
settings = get_settings()

# DATABASE URL ni runtime da beramiz
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# Metadata (eng muhim joy)
target_metadata = Base.metadata


# ----------------------------
# OFFLINE MODE
# ----------------------------
def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,       # column type change detect qiladi
    )

    with context.begin_transaction():
        context.run_migrations()


# ----------------------------
# ONLINE MODE
# ----------------------------
def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,   # 🔥 MUHIM
        )

        with context.begin_transaction():
            context.run_migrations()


# Mode tanlash
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()