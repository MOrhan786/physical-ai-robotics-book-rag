from fastapi import APIRouter, HTTPException, Depends
from typing import List
from sqlalchemy.orm import Session
from pydantic import BaseModel
from ..services.progress_service import ProgressService
from ..database import get_db
from ..api.dependencies import get_current_user
from ..models.user import User

router = APIRouter()

# Pydantic models for request/response
class UpdateProgressRequest(BaseModel):
    chapter_id: str
    progress_percentage: float
    last_read_section: str = None

class MarkChapterCompletedRequest(BaseModel):
    chapter_id: str
    last_read_section: str = None

@router.get("/user")
async def get_user_progress(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get all progress records for the current user"""
    progress_service = ProgressService(db)
    progress_records = progress_service.get_user_progress(str(current_user.id))

    return [{
        "user_id": str(record.user_id),
        "chapter_id": record.chapter_id,
        "progress_percentage": record.progress_percentage,
        "last_read_section": record.last_read_section,
        "created_at": record.created_at,
        "updated_at": record.updated_at
    } for record in progress_records]

@router.get("/user/chapter/{chapter_id}")
async def get_progress_for_chapter(chapter_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get progress for a specific user and chapter"""
    progress_service = ProgressService(db)
    progress = progress_service.get_progress_for_chapter(str(current_user.id), chapter_id)

    if not progress:
        raise HTTPException(status_code=404, detail="Progress record not found")

    return {
        "user_id": str(progress.user_id),
        "chapter_id": progress.chapter_id,
        "progress_percentage": progress.progress_percentage,
        "last_read_section": progress.last_read_section,
        "created_at": progress.created_at,
        "updated_at": progress.updated_at
    }

@router.post("/update")
async def update_progress(request: UpdateProgressRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Update or create progress for the current user and chapter"""
    progress_service = ProgressService(db)
    progress = progress_service.update_progress(
        user_id=str(current_user.id),
        chapter_id=request.chapter_id,
        progress_percentage=request.progress_percentage,
        last_read_section=request.last_read_section
    )

    return {
        "user_id": str(progress.user_id),
        "chapter_id": progress.chapter_id,
        "progress_percentage": progress.progress_percentage,
        "last_read_section": progress.last_read_section,
        "created_at": progress.created_at,
        "updated_at": progress.updated_at
    }

@router.post("/complete")
async def mark_chapter_completed(request: MarkChapterCompletedRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Mark a chapter as completed (100% progress) for the current user"""
    progress_service = ProgressService(db)
    progress = progress_service.mark_chapter_completed(
        user_id=str(current_user.id),
        chapter_id=request.chapter_id,
        last_read_section=request.last_read_section
    )

    return {
        "user_id": str(progress.user_id),
        "chapter_id": progress.chapter_id,
        "progress_percentage": progress.progress_percentage,
        "last_read_section": progress.last_read_section,
        "created_at": progress.created_at,
        "updated_at": progress.updated_at
    }

@router.get("/user/completed")
async def get_completed_chapters(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get all chapters that the current user has completed (100%)"""
    progress_service = ProgressService(db)
    completed_chapters = progress_service.get_completed_chapters(str(current_user.id))

    return [{
        "user_id": str(record.user_id),
        "chapter_id": record.chapter_id,
        "progress_percentage": record.progress_percentage,
        "last_read_section": record.last_read_section,
        "created_at": record.created_at,
        "updated_at": record.updated_at
    } for record in completed_chapters]

@router.get("/user/incomplete")
async def get_incomplete_chapters(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get all chapters that the current user has not yet completed"""
    progress_service = ProgressService(db)
    incomplete_chapters = progress_service.get_incomplete_chapters(str(current_user.id))

    return [{
        "user_id": str(record.user_id),
        "chapter_id": record.chapter_id,
        "progress_percentage": record.progress_percentage,
        "last_read_section": record.last_read_section,
        "created_at": record.created_at,
        "updated_at": record.updated_at
    } for record in incomplete_chapters]