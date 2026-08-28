import uuid
from typing import Optional, Any
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, String, ForeignKey, JSON as GenJSON
from app.models.base import BaseModel

class Hypothesis(BaseModel):
    __tablename__ = "hypotheses"
    
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"))
    hypothesis: Mapped[str] = mapped_column(Text)
    motivation: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    supporting_evidence: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    contradicting_evidence: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)
    expected_outcome: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    risk_level: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    status: Mapped[str] = mapped_column(String, default="generated")