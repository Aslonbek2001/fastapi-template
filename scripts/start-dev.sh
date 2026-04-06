#!/bin/sh

bash scripts/wait-for-db.sh

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload