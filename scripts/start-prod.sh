#!/bin/sh

bash scripts/wait-for-db.sh

alembic upgrade head

uvicorn app.main:app --host 0.0.0.0 --port 8000