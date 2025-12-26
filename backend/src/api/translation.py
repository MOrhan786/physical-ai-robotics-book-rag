from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any
from sqlalchemy.orm import Session
from pydantic import BaseModel
from ..services.translation_cache import TranslationCacheService
from ..database import get_db
import os
import sys
import logging

# Add the agents module to the path so we can import it
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'agents', 'src'))

try:
    from translation_agent import translation_agent
    TRANSLATION_AVAILABLE = True
except ImportError as e:
    logging.error(f"Failed to import translation agent: {e}")
    TRANSLATION_AVAILABLE = False
    # Create a mock translation agent
    class MockTranslationAgent:
        async def translate_chapter_content(self, chapter_content: str) -> str:
            return f"[TRANSLATION PLACEHOLDER] {chapter_content}"

    translation_agent = MockTranslationAgent()

router = APIRouter()

# Pydantic models for request/response
class TranslateRequest(BaseModel):
    content: str
    target_language: str = "ur"
    source_language: str = "en"

@router.post("/{chapter_id}")
async def translate_chapter(chapter_id: str, request: TranslateRequest, db: Session = Depends(get_db)):
    """Get chapter translation in Urdu or other target language"""
    translation_cache_service = TranslationCacheService(db)

    # Check if translation is already cached
    if request.target_language == "ur":
        # Create a cache key based on content hash and target language
        import hashlib
        content_hash = hashlib.sha256((request.content + request.target_language).encode()).hexdigest()

        cached = translation_cache_service.get_cached_translation(content_hash)
        if cached:
            return {
                "chapter_id": chapter_id,
                "original_content": request.content,
                "translated_content": cached.translated_text,
                "target_language": request.target_language,
                "source_language": request.source_language,
                "cached": True
            }

    # Perform translation
    if TRANSLATION_AVAILABLE:
        try:
            translated_content = await translation_agent.translate_chapter_content(request.content)
        except Exception as e:
            logging.error(f"Translation error: {e}")
            translated_content = f"[Translation failed: {str(e)}] {request.content}"
    else:
        translated_content = f"[TRANSLATION PLACEHOLDER - Agent unavailable] {request.content}"

    # Cache the translation if it's in Urdu
    if request.target_language == "ur":
        translation_cache_service.cache_translation(
            source_text=request.content,
            translated_text=translated_content,
            target_language=request.target_language
        )

    return {
        "chapter_id": chapter_id,
        "original_content": request.content,
        "translated_content": translated_content,
        "target_language": request.target_language,
        "source_language": request.source_language,
        "cached": False
    }

@router.get("/{chapter_id}/cache/{cache_key}")
async def get_cached_translation(chapter_id: str, cache_key: str, db: Session = Depends(get_db)):
    """Get cached translation if available"""
    translation_cache_service = TranslationCacheService(db)

    cached_translation = translation_cache_service.get_cached_translation(cache_key)

    if not cached_translation:
        raise HTTPException(status_code=404, detail="Cached translation not found")

    return {
        "cache_key": cached_translation.cache_key,
        "source_text_hash": cached_translation.source_text_hash,
        "translated_text": cached_translation.translated_text,
        "target_language": cached_translation.target_language,
        "created_at": cached_translation.created_at
    }