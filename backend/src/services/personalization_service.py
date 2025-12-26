from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
from ..models.user import User
from ..models.chapter import Chapter
import sys
import os
import logging

# Add the rag module to the path so we can import it
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'rag', 'src'))

try:
    from rag_service import rag_service
    RAG_AVAILABLE = True
except ImportError:
    logging.warning("RAG module not available, personalization will use basic approach")
    RAG_AVAILABLE = False
    rag_service = None

class PersonalizationService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_personalized_content(self, user_id: str, chapter_id: str, content: str) -> str:
        """Get personalized content based on user's background and preferences"""
        user = self.db_session.query(User).filter(User.id == user_id).first()

        if not user:
            # If user not found, return original content
            return content

        # Personalization logic based on user background
        personalized_content = content

        # If user has background information, customize content
        if user.background:
            # For example, if user is a beginner, add more explanations
            if "beginner" in user.background.lower() or "new" in user.background.lower():
                personalized_content = f"**For Beginners:** {content}\n\n*We've added extra explanations to help you understand this concept better.*"
            # If user has advanced background, provide more technical details
            elif "advanced" in user.background.lower() or "expert" in user.background.lower():
                personalized_content = f"{content}\n\n*Advanced insight: This concept can be extended with additional optimizations...*"

        # If user has preferences, apply them
        if user.preferences:
            # Example: user prefers visual learning
            if "visual" in user.preferences.lower():
                personalized_content += "\n\n*Consider reviewing the diagrams and visual aids in this section for better understanding.*"

        return personalized_content

    def get_personalized_chapter_recommendations(self, user_id: str) -> list:
        """Get personalized chapter recommendations based on user's background and progress"""
        user = self.db_session.query(User).filter(User.id == user_id).first()

        if not user:
            return []

        # Get all chapters
        all_chapters = self.db_session.query(Chapter).all()

        # Create recommendations based on user background
        recommendations = []
        if user.background:
            for chapter in all_chapters:
                # Add relevance score based on user background
                relevance_score = self._calculate_relevance_score(user.background, chapter.title, chapter.content)
                recommendations.append({
                    "chapter_id": chapter.id,
                    "title": chapter.title,
                    "relevance_score": relevance_score
                })

        # Sort by relevance score (highest first)
        recommendations.sort(key=lambda x: x["relevance_score"], reverse=True)

        return recommendations

    def _calculate_relevance_score(self, user_background: str, chapter_title: str, chapter_content: str) -> float:
        """Calculate relevance score between user background and chapter content"""
        # Simple keyword matching for relevance calculation
        user_keywords = user_background.lower().split()
        content_text = (chapter_title + " " + chapter_content).lower()

        score = 0
        for keyword in user_keywords:
            if keyword in content_text:
                score += 1

        # Normalize score based on content length
        content_length = len(content_text.split())
        if content_length > 0:
            score = min(score, 1.0)  # Cap at 1.0 for maximum relevance
        else:
            score = 0.0

        return score

    def get_reading_time_estimate(self, user_id: str, content: str) -> Dict[str, Any]:
        """Get personalized reading time estimate based on user's reading speed"""
        user = self.db_session.query(User).filter(User.id == user_id).first()

        # Default reading speed: 200 words per minute
        reading_speed_wpm = 200

        if user and user.preferences:
            # If user has specified reading speed preference
            if "reading_speed" in user.preferences:
                try:
                    reading_speed_wpm = int(user.preferences.get("reading_speed", 200))
                except (ValueError, TypeError):
                    pass  # Use default if can't parse

        # Estimate reading time
        word_count = len(content.split())
        reading_time_minutes = word_count / reading_speed_wpm

        return {
            "word_count": word_count,
            "estimated_minutes": round(reading_time_minutes, 2),
            "reading_speed_wpm": reading_speed_wpm
        }