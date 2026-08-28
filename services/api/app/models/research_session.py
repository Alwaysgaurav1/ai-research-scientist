import uuid
from datetime import datetime
from typing import Optional, Any
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, String, Float, Integer, ForeignKey, JSON as GenJSON
from sqlalchemy.sql import func
from app.models.base import BaseModel

class ResearchSession(BaseModel):
    __tablename__ = "research_sessions"
    
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"))
    stage: Mapped[str] = mapped_column(String)
    input_data: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    output_data: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    latency_ms: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    tokens_used: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    status: Mapped[str] = mapped_column(String)

class WorkflowStep(BaseModel):
    __tablename__ = "workflow_steps"
    
    session_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("research_sessions.id"))
    agent_name: Mapped[str] = mapped_column(String)
    step_type: Mapped[str] = mapped_column(String)
    input_data: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    output_data: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    latency_ms: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    tokens_used: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    status: Mapped[str] = mapped_column(String)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    started_at: Mapped[datetime] = mapped_column(server_default=func.now())
    completed_at: Mapped[Optional[datetime]] = mapped_column(nullable=True)