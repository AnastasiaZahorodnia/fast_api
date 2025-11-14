import time
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.concurrency import run_in_threadpool
from src.core.database import get_db

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        duration = round((time.perf_counter() - start) * 1000, 2)

        entry = {
            "path": request.url.path,
            "method": request.method,
            "status": response.status_code,
            "duration_ms": duration,
        }

        # лог сохраняем через threadpool, чтобы не блокировать event loop
        db = get_db()
        await run_in_threadpool(lambda: db["logs"].insert_one(entry))

        return response
