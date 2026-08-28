from typing import Optional, Any
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, JSON as GenJSON
from app.models.base import BaseModel

class EvaluationRun(BaseModel):
    __tablename__ = "evaluation_runs"
    
    run_name: Mapped[str] = mapped_column(String)
    config: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    retrieval_metrics: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    generation_metrics: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    research_metrics: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)