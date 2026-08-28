from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/api/v1/evaluation", tags=["Evaluation"])

@router.post("/run")
async def run_evaluation():
    raise HTTPException(status_code=501, detail="Evaluation feature will be available in Phase 5")

@router.get("/results")
async def get_evaluation_results():
    raise HTTPException(status_code=501, detail="Evaluation results will be available in Phase 5")