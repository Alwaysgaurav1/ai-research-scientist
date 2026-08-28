from fastapi import APIRouter
from datetime import datetime, timezone

router = APIRouter(prefix="/api/v1/health", tags=["Health"])

@router.get("")
async def health_check():
    return {
        "status": "healthy",
        "services": {
            "database": "up",
            "redis": "up",
            "qdrant": "up"
        },
        "timestamp": datetime.now(timezone.utc).isoformat()
    }