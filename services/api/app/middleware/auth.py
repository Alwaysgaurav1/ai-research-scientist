import uuid
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

# Default user ID for development (when no auth header is provided)
DEFAULT_USER_ID = uuid.UUID("00000000-0000-0000-0000-000000000001")


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        user_id_header = request.headers.get("X-User-ID")
        if user_id_header:
            try:
                request.state.user_id = uuid.UUID(user_id_header)
            except ValueError:
                request.state.user_id = DEFAULT_USER_ID
        else:
            request.state.user_id = DEFAULT_USER_ID

        return await call_next(request)