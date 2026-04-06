# app/shared/logging/middleware.py
import time
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

from app.shared.logging.config import get_logger

logger = get_logger("app.request")


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()

        response = await call_next(request)

        process_time = round((time.perf_counter() - start_time) * 1000, 2)

        logger.info(
            "Request completed | method=%s path=%s status_code=%s duration_ms=%s",
            request.method,
            request.url.path,
            response.status_code,
            process_time,
        )

        return response