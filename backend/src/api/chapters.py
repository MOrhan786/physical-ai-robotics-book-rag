from fastapi import APIRouter, HTTPException, Depends
from typing import List
from sqlalchemy.orm import Session
from pydantic import BaseModel
from ..services.chapter_service import ChapterService
from ..database import get_db

router = APIRouter()

# Pydantic models for request/response
class PersonalizedChapterRequest(BaseModel):
    user_id: str

@router.get("/")
async def get_all_chapters(db: Session = Depends(get_db)):
    """Get all textbook chapters"""
    chapter_service = ChapterService(db)
    chapters = chapter_service.get_all_chapters()

    return [{
        "id": str(chapter.id),
        "title": chapter.title,
        "module": chapter.module,
        "created_at": chapter.created_at,
        "updated_at": chapter.updated_at
    } for chapter in chapters]

@router.get("/{chapter_id}")
async def get_chapter(chapter_id: str, db: Session = Depends(get_db)):
    """Get a specific chapter"""
    chapter_service = ChapterService(db)
    chapter = chapter_service.get_chapter_by_id(chapter_id)

    if not chapter:
        raise HTTPException(status_code=404, detail="Chapter not found")

    return {
        "id": str(chapter.id),
        "title": chapter.title,
        "module": chapter.module,
        "content": chapter.content,
        "created_at": chapter.created_at,
        "updated_at": chapter.updated_at
    }

@router.get("/{chapter_id}/personalized")
async def get_personalized_chapter(chapter_id: str, user_id: str, db: Session = Depends(get_db)):
    """Get a personalized version of a chapter based on user's background"""
    chapter_service = ChapterService(db)
    personalized_chapter = chapter_service.get_personalized_chapter(user_id, chapter_id)

    if not personalized_chapter:
        raise HTTPException(status_code=404, detail="Chapter not found")

    return personalized_chapter

@router.get("/recommendations")
async def get_chapter_recommendations(user_id: str, db: Session = Depends(get_db)):
    """Get personalized chapter recommendations for a user"""
    chapter_service = ChapterService(db)
    recommendations = chapter_service.get_personalized_chapter_recommendations(user_id)

    return recommendations