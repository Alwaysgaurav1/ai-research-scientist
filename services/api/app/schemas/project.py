import uuid
from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel, Field

class ProjectCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=500)
    research_question: str = Field(..., min_length=10)
    description: Optional[str] = None
    settings: Optional[dict[str, Any]] = None

class ProjectUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=500)
    research_question: Optional[str] = Field(None, min_length=10)
    description: Optional[str] = None
    status: Optional[str] = None
    settings: Optional[dict[str, Any]] = None

class ProjectResponse(BaseModel):
    id: uuid.UUID
    user_id: Optional[uuid.UUID] = None
    title: str
    research_question: str
    description: Optional[str] = None
    status: str
    settings: Optional[dict[str, Any]] = None
    created_at: datetime
    updated_at: datetime
    paper_count: int = 0
    hypothesis_count: int = 0
    
    model_config = {"from_attributes": True}