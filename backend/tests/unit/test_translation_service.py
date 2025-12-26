import unittest
from unittest.mock import Mock, patch, MagicMock
from backend.src.services.translation_cache import TranslationCacheService
from sqlalchemy.orm import Session


class TestTranslationService(unittest.TestCase):
    def setUp(self):
        self.mock_db_session = Mock(spec=Session)
        self.translation_service = TranslationCacheService(self.mock_db_session)

    def test_cache_translation_new(self):
        """Test caching a new translation"""
        # Arrange
        source_text = "Hello, world!"
        translated_text = "ہیلو، دنیا!"
        target_language = "ur"

        mock_cache_entry = Mock()
        mock_cache_entry.id = "test-id"
        self.mock_db_session.add.return_value = None
        self.mock_db_session.commit.return_value = None
        self.mock_db_session.refresh.return_value = mock_cache_entry

        # Act
        result = self.translation_service.cache_translation(source_text, translated_text, target_language)

        # Assert
        self.mock_db_session.add.assert_called_once()
        self.mock_db_session.commit.assert_called_once()
        self.assertEqual(result.translated_text, translated_text)

    def test_cache_translation_existing(self):
        """Test caching a translation that already exists"""
        # Arrange
        source_text = "Hello, world!"
        translated_text = "ہیلو، دنیا!"
        target_language = "ur"

        # Mock existing cache entry
        existing_cache = Mock()
        existing_cache.translated_text = translated_text
        existing_cache.target_language = target_language
        self.mock_db_session.query.return_value.filter.return_value.first.return_value = existing_cache

        # Act
        result = self.translation_service.cache_translation(source_text, translated_text, target_language)

        # Assert
        # Should return existing entry without adding new one
        self.mock_db_session.add.assert_not_called()
        self.assertEqual(result, existing_cache)

    def test_is_translation_cached(self):
        """Test checking if a translation is already cached"""
        # Arrange
        source_text = "Hello, world!"
        target_language = "ur"

        # Mock cache query
        mock_query = Mock()
        self.mock_db_session.query.return_value = mock_query
        mock_query.filter.return_value.first.return_value = Mock()

        # Act
        result = self.translation_service.is_translation_cached(source_text, target_language)

        # Assert
        self.assertTrue(result)

    def test_is_translation_not_cached(self):
        """Test checking if a translation is not cached"""
        # Arrange
        source_text = "Hello, world!"
        target_language = "ur"

        # Mock cache query with no results
        mock_query = Mock()
        self.mock_db_session.query.return_value = mock_query
        mock_query.filter.return_value.first.return_value = None

        # Act
        result = self.translation_service.is_translation_cached(source_text, target_language)

        # Assert
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()