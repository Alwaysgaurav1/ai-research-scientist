from fastapi import APIRouter, UploadFile, File, HTTPException

router = APIRouter(prefix="/api/v1/documents", tags=["Documents"])

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    raise HTTPException(status_code=501, detail="Document upload will be available in Phase 5")

@router.post("/ingest")
async def ingest_documents():
    raise HTTPException(status_code=501, detail="Document ingest will be available in Phase 5")