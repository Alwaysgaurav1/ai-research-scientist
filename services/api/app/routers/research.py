from fastapi import APIRouter, HTTPException
from app.schemas.research import (
    ResearchAnalyzeRequest, ResearchSearchRequest, ResearchSynthesisRequest,
    ResearchGapsRequest, ResearchHypothesesRequest, ResearchExperimentRequest,
    ResearchReportRequest
)

router = APIRouter(prefix="/api/v1/research", tags=["Research"])

def stub_response():
    raise HTTPException(status_code=501, detail={"message": "Research analysis will be available in Phase 5", "status": "not_implemented"})

@router.post("/analyze")
async def analyze(request: ResearchAnalyzeRequest): return stub_response()

@router.post("/search")
async def search(request: ResearchSearchRequest): return stub_response()

@router.post("/synthesize")
async def synthesize(request: ResearchSynthesisRequest): return stub_response()

@router.post("/gaps")
async def gaps(request: ResearchGapsRequest): return stub_response()

@router.post("/hypotheses")
async def hypotheses(request: ResearchHypothesesRequest): return stub_response()

@router.post("/experiments")
async def experiments(request: ResearchExperimentRequest): return stub_response()

@router.post("/report")
async def report(request: ResearchReportRequest): return stub_response()