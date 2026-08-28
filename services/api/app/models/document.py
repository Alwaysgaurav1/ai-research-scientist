import uuid
from datetime import datetime
from typing import Optional, Any
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Text, String, Integer, ForeignKey, JSON as GenJSON
from sqlalchemy.sql import func
from app.models.base import BaseModel

class Document(BaseModel):
    __tablename__ = "documents"
    
    project_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("projects.id"))
    filename: Mapped[str] = mapped_column(String)
    content_type: Mapped[str] = mapped_column(String)
    source_type: Mapped[str] = mapped_column(String)
    file_size: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    metadata_: Mapped[Optional[dict[str, Any]]] = mapped_column("metadata", GenJSON, nullable=True)
    uploaded_at: Mapped[datetime] = mapped_column(server_default=func.now())

class DocumentChunk(BaseModel):
    __tablename__ = "document_chunks"
    
    document_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("documents.id"))
    content: Mapped[str] = mapped_column(Text)
    section: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    chunk_index: Mapped[int] = mapped_column(Integer)
    metadata_: Mapped[Optional[dict[str, Any]]] = mapped_column("metadata", GenJSON, nullable=True)
    embedding_id: Mapped[Optional[str]] = mapped_column(String, nullable=True)