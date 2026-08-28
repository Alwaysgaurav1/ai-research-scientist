import uuid
from typing import Optional, Any
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, String, JSON as GenJSON
from app.models.base import BaseModel

class Project(BaseModel):
    __tablename__ = "projects"
    
    user_id: Mapped[Optional[uuid.UUID]] = mapped_column(nullable=True)
    title: Mapped[str] = mapped_column(String(500))
    research_question: Mapped[str] = mapped_column(Text)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String, default="active")
    settings: Mapped[Optional[dict[str, Any]]] = mapped_column(GenJSON, nullable=True)