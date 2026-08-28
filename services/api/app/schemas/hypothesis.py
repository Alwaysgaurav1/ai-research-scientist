import uuid
from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel

class HypothesisResponse(BaseModel):
    id: uuid.UUID
    project_id: uuid.UUID
    hypothesis: str
    motivation: Optional[str] = None
    supporting_evidence: Optional[dict[str, Any]] = None
    contradicting_evidence: Optional[dict[str, Any]] = None
    expected_outcome: Optional[str] = None
    risk_level: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: datetime
    
    model_config = {"from_attributes": True}

class ExperimentResponse(BaseModel):
    id: uuid.UUID
    project_id: uuid.UUID
    hypothesis_id: Optional[uuid.UUID] = None
    title: str
    objective: Optional[str] = None
    configuration: Optional[dict[str, Any]] = None
    evaluation_metrics: Optional[dict[str, Any]] = None
    status: str
    results: Optional[dict[str, Any]] = None
    created_at: datetime
    updated_at: datetime
    
    model_config = {"from_attributes": True}