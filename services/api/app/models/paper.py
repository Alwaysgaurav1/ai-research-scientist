import uuid
from datetime import datetime
from typing import Optional, Any
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, String, Integer, Float, ForeignKey, JSON as GenJSON
from sqlalchemy.sql import func
from app.models.base import BaseModel

class Paper(BaseModel):
    __tablename__ = "papers"
    
    title: Mapped[str] = mapped_column(String)
    authors: Mapped[list[dict[str, Any]]] = mapped_column(GenJSON)
    year: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    abstract: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    venue: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    doi: Mapped[Optional[str]] = mapped_column(String, unique=True, nullable=True)
    arxiv_id: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    url: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    source_type: Mapped[str] = mapped_column(String)
    methodology: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    results: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    limitations: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    metadata_: Mapped[Optional[dict[str, Any]]] = mapped_column("metadata", GenJSON, nullable=True)

class ProjectPaper(BaseModel):
    __tablename__ = "project_papers"
    
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"))
    paper_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("papers.id"))
    relevance_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    extracted_info: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    added_at: Mapped[datetime] = mapped_column(server_default=func.now())

class PaperChunk(BaseModel):
    __tablename__ = "paper_chunks"
    
    paper_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("papers.id"))
    content: Mapped[str] = mapped_column(Text)
    section: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    page: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    chunk_index: Mapped[int] = mapped_column(Integer)
    metadata_: Mapped[Optional[dict[str, Any]]] = mapped_column("metadata", GenJSON, nullable=True)
    embedding_id: Mapped[Optional[str]] = mapped_column(String, nullable=True)