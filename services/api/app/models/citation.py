import uuid
from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, String, Integer, ForeignKey
from app.models.base import BaseModel

class Citation(BaseModel):
    __tablename__ = "citations"
    
    paper_id: Mapped[Optional[uuid.UUID]] = mapped_column(ForeignKey("papers.id"), nullable=True)
    chunk_id: Mapped[Optional[uuid.UUID]] = mapped_column(ForeignKey("paper_chunks.id"), nullable=True)
    citation_key: Mapped[str] = mapped_column(String)
    excerpt: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    section: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    page: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    url: Mapped[Optional[str]] = mapped_column(String, nullable=True)