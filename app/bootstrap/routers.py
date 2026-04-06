# app/bootstrap/routers.py
from fastapi import FastAPI

from app.config.loader import get_settings
# from app.modules.documents.presentation.endpoints.document import router as document_router
# from app.modules.rag.presentation.endpoints.rag import router as rag_router

settings = get_settings()


def register_routers(app: FastAPI) -> None:
    pass
    # app.include_router(document_router, prefix=settings.API_V1_PREFIX)
    # app.include_router(rag_router, prefix=settings.API_V1_PREFIX)