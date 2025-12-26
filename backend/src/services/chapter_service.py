from typing import List, Optional
from sqlalchemy.orm import Session
from ..models.chapter import Chapter
from ..models.user import User
from .personalization_service import PersonalizationService

class ChapterService:
    def __init__(self, db_session: Session):
        self.db_session = db_session
        self.personalization_service = PersonalizationService(db_session)

    def get_all_chapters(self) -> List[Chapter]:
        """Get all textbook chapters"""
        return self.db_session.query(Chapter).all()

    def get_chapter_by_id(self, chapter_id: str) -> Optional[Chapter]:
        """Get a specific chapter by ID"""
        return self.db_session.query(Chapter).filter(Chapter.id == chapter_id).first()

    def get_chapter_by_module(self, module: str) -> List[Chapter]:
        """Get chapters by module"""
        return self.db_session.query(Chapter).filter(Chapter.module == module).all()

    def get_personalized_chapter(self, user_id: str, chapter_id: str) -> Optional[dict]:
        """Get a personalized version of a chapter based on user's background"""
        chapter = self.get_chapter_by_id(chapter_id)

        if not chapter:
            return None

        # Get personalized content
        personalized_content = self.personalization_service.get_personalized_content(
            user_id, chapter_id, chapter.content
        )

        # Get reading time estimate
        reading_time = self.personalization_service.get_reading_time_estimate(
            user_id, chapter.content
        )

        return {
            "id": chapter.id,
            "title": chapter.title,
            "module": chapter.module,
            "content": personalized_content,
            "estimated_reading_time": reading_time,
            "created_at": chapter.created_at,
            "updated_at": chapter.updated_at
        }

    def get_personalized_chapter_recommendations(self, user_id: str) -> List[dict]:
        """Get personalized chapter recommendations for a user"""
        recommendations = self.personalization_service.get_personalized_chapter_recommendations(user_id)

        # Get full chapter details for each recommendation
        detailed_recommendations = []
        for rec in recommendations:
            chapter = self.get_chapter_by_id(rec["chapter_id"])
            if chapter:
                detailed_recommendations.append({
                    "id": chapter.id,
                    "title": chapter.title,
                    "module": chapter.module,
                    "relevance_score": rec["relevance_score"]
                })

        return detailed_recommendations