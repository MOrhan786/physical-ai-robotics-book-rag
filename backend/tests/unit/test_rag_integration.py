import unittest
from unittest.mock import Mock, patch, MagicMock
from backend.src.services.content_service import ContentService
from sqlalchemy.orm import Session


class TestRAGIntegration(unittest.TestCase):
    def setUp(self):
        self.mock_db_session = Mock(spec=Session)
        self.content_service = ContentService(self.mock_db_session)

    @patch('backend.src.services.content_service.RAG_AVAILABLE', True)
    @patch('backend.src.services.content_service.vector_store')
    def test_create_chapter_with_rag_indexing(self, mock_vector_store):
        """Test that creating a chapter also indexes it in the vector store"""
        # Arrange
        title = "Test Chapter"
        module = "TEST"
        content = "This is test content for RAG indexing"

        # Mock the database operations
        mock_chapter = Mock()
        mock_chapter.id = "test-id"
        self.mock_db_session.add.return_value = None
        self.mock_db_session.commit.return_value = None
        self.mock_db_session.refresh.return_value = mock_chapter

        # Act
        result = self.content_service.create_chapter(title, module, content)

        # Assert
        mock_vector_store.add_chapter_content.assert_called_once_with(
            chapter_id="test-id",
            title=title,
            content=content,
            module=module
        )

    @patch('backend.src.services.content_service.RAG_AVAILABLE', False)
    @patch('backend.src.services.content_service.vector_store')
    def test_create_chapter_without_rag_fallback(self, mock_vector_store):
        """Test that creating a chapter works even when RAG is not available"""
        # Arrange
        title = "Test Chapter"
        module = "TEST"
        content = "This is test content"

        # Mock the database operations
        mock_chapter = Mock()
        mock_chapter.id = "test-id"
        self.mock_db_session.add.return_value = None
        self.mock_db_session.commit.return_value = None
        self.mock_db_session.refresh.return_value = mock_chapter

        # Act
        result = self.content_service.create_chapter(title, module, content)

        # Assert - database operations should still work
        self.mock_db_session.add.assert_called_once()
        self.mock_db_session.commit.assert_called_once()
        # RAG indexing should not be called
        mock_vector_store.add_chapter_content.assert_not_called()


if __name__ == '__main__':
    unittest.main()