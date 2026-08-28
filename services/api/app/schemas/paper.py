import uuid
from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel

class PaperCreate(BaseModel):
    title: str
    authors: list[dict[str, Any]]
    year: Optional[int] = None
    abstract: Optional[str] = None
    venue: Optional[str] = None
    doi: Optional[str] = None
    arxiv_id: Optional[str] = None
    url: Optional[str] = None
    source_type: str

class PaperResponse(BaseModel):
    id: uuid.UUID
    title: str
    authors: list[dict[str, Any]]
    year: Optional[int] = None
    abstract: Optional[str] = None
    venue: Optional[str] = None
    doi: Optional[str] = None
    arxiv_id: Optional[str] = None
    url: Optional[str] = None
    source_type: str
    methodology: Optional[str] = None
    results: Optional[str] = None
    limitations: Optional[str] = None
    metadata_: Optional[dict[str, Any]] = None
    created_at: datetime
    
    model_config = {"from_attributes": True}

class PaperSearchRequest(BaseModel):
    query: str
    sources: Optional[list[str]] = None
    limit: int = 20

class PaperCompareRequest(BaseModel):
    paper_ids: list[uuid.UUID]