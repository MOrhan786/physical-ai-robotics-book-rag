from typing import Optional
from sqlalchemy.orm import Session
from ..models.translation_cache import TranslationCache
import hashlib
from datetime import datetime

class TranslationCacheService:
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_cached_translation(self, cache_key: str) -> Optional[TranslationCache]:
        """Get cached translation by cache key"""
        return self.db_session.query(TranslationCache).filter(
            TranslationCache.cache_key == cache_key
        ).first()

    def cache_translation(self, source_text: str, translated_text: str, target_language: str) -> TranslationCache:
        """Cache a translation"""
        # Create a hash of the source text to use as a unique identifier
        source_hash = hashlib.sha256(source_text.encode()).hexdigest()
        cache_key = f"{source_hash}_{target_language}"

        # Check if this translation already exists in cache
        existing = self.db_session.query(TranslationCache).filter(
            TranslationCache.source_text_hash == source_hash,
            TranslationCache.target_language == target_language
        ).first()

        if existing:
            return existing

        # Create new cache entry
        cache_entry = TranslationCache(
            cache_key=cache_key,
            source_text_hash=source_hash,
            translated_text=translated_text,
            target_language=target_language
        )

        self.db_session.add(cache_entry)
        self.db_session.commit()
        self.db_session.refresh(cache_entry)

        return cache_entry

    def is_translation_cached(self, source_text: str, target_language: str) -> bool:
        """Check if a translation is already cached"""
        source_hash = hashlib.sha256(source_text.encode()).hexdigest()

        existing = self.db_session.query(TranslationCache).filter(
            TranslationCache.source_text_hash == source_hash,
            TranslationCache.target_language == target_language
        ).first()

        return existing is not None