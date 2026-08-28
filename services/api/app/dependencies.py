import uuid
from fastapi import Request
from app.database import get_db
from app.config import get_settings

# Default user ID for development (when no auth header is provided)
DEFAULT_USER_ID = uuid.UUID("00000000-0000-0000-0000-000000000001")


def get_current_user_id(request: Request) -> uuid.UUID:
    user_id = getattr(request.state, "user_id", None)
    if user_id is not None:
        return user_id
    return DEFAULT_USER_ID


__all__ = ["get_db", "get_settings", "get_current_user_id"]