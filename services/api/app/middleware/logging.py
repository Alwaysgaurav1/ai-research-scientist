import uuid
import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
import structlog

logger = structlog.get_logger()

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = str(uuid.uuid4())
        start_time = time.time()
        
        structlog.contextvars.bind_contextvars(request_id=request_id)
        
        response = await call_next(request)
        
        duration_ms = (time.time() - start_time) * 1000
        logger.info("request_completed", 
                    method=request.method, 
                    path=request.url.path, 
                    status_code=response.status_code, 
                    duration_ms=duration_ms)
        
        response.headers["X-Request-ID"] = request_id
        return response