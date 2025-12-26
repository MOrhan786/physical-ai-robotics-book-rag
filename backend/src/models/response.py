from sqlalchemy import Column, String, Integer, Text, DateTime, Float, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from .user import Base

class Response(Base):
    __tablename__ = "responses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    question_id = Column(UUID(as_uuid=True), ForeignKey("questions.id"), nullable=False)
    response_text = Column(Text, nullable=False)
    sources = Column(Text)  # JSON string for list of cited chapter sections
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    confidence_score = Column(Float)  # 0-1 confidence in response