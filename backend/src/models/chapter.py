from sqlalchemy import Column, String, Integer, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from .user import Base

class Chapter(Base):
    __tablename__ = "chapters"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    module = Column(String, nullable=False)  # ROS2, GazeboUnity, NVIDIAIsaac, VLA
    content = Column(Text, nullable=False)  # Full chapter content
    word_count = Column(Integer)  # For reading time estimates
    sections = Column(Text)  # JSON string for list of section titles
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())