import time
from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from app.config import get_settings

settings = get_settings()
_rate_limits = {}

class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        now = time.time()
        
        if client_ip in _rate_limits:
            _rate_limits[client_ip] = [ts for ts in _rate_limits[client_ip] if now - ts < settings.API_RATE_LIMIT_WINDOW]
        else:
            _rate_limits[client_ip] = []
            
        if len(_rate_limits[client_ip]) >= settings.API_RATE_LIMIT:
            return JSONResponse(status_code=429, content={"detail": "Too Many Requests", "error_code": "RATE_LIMIT_EXCEEDED"})
            
        _rate_limits[client_ip].append(now)
        return await call_next(request)