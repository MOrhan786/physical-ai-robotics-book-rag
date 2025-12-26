from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from .user import Base

class TranslationCache(Base):
    __tablename__ = "translation_cache"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    cache_key = Column(String, nullable=False, unique=True)  # Unique cache key based on content hash
    source_text_hash = Column(String, nullable=False)  # Hash of the source text
    translated_text = Column(Text, nullable=False)  # Translated content
    target_language = Column(String, nullable=False)  # Target language code (e.g., "ur")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True))  # Cache expiration