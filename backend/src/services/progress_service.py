from typing import List, Optional
from sqlalchemy.orm import Session
from ..models.user_progress import UserProgress
from ..models.chapter import Chapter

class ProgressService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_user_progress(self, user_id: str) -> List[UserProgress]:
        """Get all progress records for a user"""
        return self.db_session.query(UserProgress).filter(UserProgress.user_id == user_id).all()

    def get_progress_for_chapter(self, user_id: str, chapter_id: str) -> Optional[UserProgress]:
        """Get progress for a specific user and chapter"""
        return self.db_session.query(UserProgress).filter(
            UserProgress.user_id == user_id,
            UserProgress.chapter_id == chapter_id
        ).first()

    def update_progress(self, user_id: str, chapter_id: str, progress_percentage: float, last_read_section: Optional[str] = None) -> UserProgress:
        """Update or create progress for a user and chapter"""
        progress = self.get_progress_for_chapter(user_id, chapter_id)

        if progress:
            # Update existing progress
            progress.progress_percentage = progress_percentage
            if last_read_section:
                progress.last_read_section = last_read_section
        else:
            # Create new progress record
            progress = UserProgress(
                user_id=user_id,
                chapter_id=chapter_id,
                progress_percentage=progress_percentage,
                last_read_section=last_read_section
            )
            self.db_session.add(progress)

        self.db_session.commit()
        self.db_session.refresh(progress)
        return progress

    def mark_chapter_completed(self, user_id: str, chapter_id: str, last_read_section: Optional[str] = None) -> UserProgress:
        """Mark a chapter as completed (100% progress)"""
        return self.update_progress(user_id, chapter_id, 100.0, last_read_section)

    def get_completed_chapters(self, user_id: str) -> List[UserProgress]:
        """Get all chapters that a user has completed (100%)"""
        return self.db_session.query(UserProgress).filter(
            UserProgress.user_id == user_id,
            UserProgress.progress_percentage == 100.0
        ).all()

    def get_incomplete_chapters(self, user_id: str) -> List[UserProgress]:
        """Get all chapters that a user has not yet completed"""
        return self.db_session.query(UserProgress).filter(
            UserProgress.user_id == user_id,
            UserProgress.progress_percentage < 100.0
        ).all()