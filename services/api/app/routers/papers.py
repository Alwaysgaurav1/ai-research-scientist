import uuid
from fastapi import APIRouter, HTTPException
from app.schemas.paper import PaperSearchRequest, PaperCompareRequest

router = APIRouter(prefix="/api/v1/papers", tags=["Papers"])

@router.get("/{paper_id}")
async def get_paper(paper_id: uuid.UUID):
    raise HTTPException(status_code=501, detail="Paper details will be available in Phase 5")

@router.post("/search")
async def search_papers(request: PaperSearchRequest):
    raise HTTPException(status_code=501, detail="Paper search will be available in Phase 5")

@router.post("/compare")
async def compare_papers(request: PaperCompareRequest):
    raise HTTPException(status_code=501, detail="Paper compare will be available in Phase 5")