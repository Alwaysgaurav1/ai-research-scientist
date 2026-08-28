import uuid
from typing import Optional
from pydantic import BaseModel

class ResearchAnalyzeRequest(BaseModel):
    project_id: uuid.UUID
    research_question: str

class ResearchSearchRequest(BaseModel):
    project_id: uuid.UUID
    query: str
    sources: Optional[list[str]] = None
    max_results: int = 20

class ResearchSynthesisRequest(BaseModel):
    project_id: uuid.UUID

class ResearchGapsRequest(BaseModel):
    project_id: uuid.UUID

class ResearchHypothesesRequest(BaseModel):
    project_id: uuid.UUID
    max_hypotheses: int = 5

class ResearchExperimentRequest(BaseModel):
    project_id: uuid.UUID
    hypothesis_id: Optional[uuid.UUID] = None

class ResearchReportRequest(BaseModel):
    project_id: uuid.UUID
    sections: Optional[list[str]] = None