import uuid
from typing import Optional, Any
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey, JSON as GenJSON
from app.models.base import BaseModel

class Report(BaseModel):
    __tablename__ = "reports"
    
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"))
    title: Mapped[str] = mapped_column(String)
    sections: Mapped[Optional[list[dict[str, Any]]]] = mapped_column(GenJSON, nullable=True)
    citations: Mapped[Optional[list[dict[str, Any]]]] = mapped_column(GenJSON, nullable=True)
    format: Mapped[str] = mapped_column(String, default="markdown")
    status: Mapped[str] = mapped_column(String, default="draft")