# Vazifasi:

# - FastAPI app yaratish
# - config ni olish
# - logging ni ulash
# - middleware ulash
# - exception handler ulash
# - routerlarni ulash


from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.bootstrap.routers import register_routers
from app.config.loader import get_settings
from app.shared.exceptions.handlers import register_exception_handlers
from app.shared.logging.config import configure_logging, get_logger
from app.shared.logging.middleware import LoggingMiddleware

settings = get_settings()
configure_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application is starting", extra={"environment": settings.APP_ENV})
    yield
    logger.info("Application is stopping")


def create_application() -> FastAPI:
    app = FastAPI(
        
        title=settings.APP_NAME,
        debug=settings.DEBUG,
        version=settings.APP_VERSION,
        lifespan=lifespan,
        docs_url="/docs" if settings.DEBUG else None,
        redoc_url="/redoc" if settings.DEBUG else None,
        openapi_url="/openapi.json" if settings.DEBUG else None,
    )

    app.add_middleware(LoggingMiddleware)

    register_exception_handlers(app)
    # register_routers(app)

    return app


app = create_application()



# bootstrap + moduls qoldi.







