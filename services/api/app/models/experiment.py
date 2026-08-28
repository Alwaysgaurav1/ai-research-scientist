import uuid
from typing import Optional, Any
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, String, ForeignKey, JSON as GenJSON
from app.models.base import BaseModel

class Experiment(BaseModel):
    __tablename__ = "experiments"
    
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"))
    hypothesis_id: Mapped[Optional[uuid.UUID]] = mapped_column(ForeignKey("hypotheses.id"), nullable=True)
    title: Mapped[str] = mapped_column(String)
    objective: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    configuration: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    evaluation_metrics: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    status: Mapped[str] = mapped_column(String, default="planned")
    results: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)