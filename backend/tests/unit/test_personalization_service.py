import unittest
from unittest.mock import Mock
from backend.src.services.personalization_service import PersonalizationService
from sqlalchemy.orm import Session


class TestPersonalizationService(unittest.TestCase):
    def setUp(self):
        self.mock_db_session = Mock(spec=Session)
        self.personalization_service = PersonalizationService(self.mock_db_session)

    def test_get_personalized_content_for_beginner(self):
        """Test getting personalized content for a beginner user"""
        # Arrange
        user_id = "test-user"
        chapter_id = "test-chapter"
        content = "This is the original content."

        # Mock user query
        mock_user = Mock()
        mock_user.background = "beginner"
        mock_user.preferences = None
        self.mock_db_session.query.return_value.filter.return_value.first.return_value = mock_user

        # Act
        result = self.personalization_service.get_personalized_content(user_id, chapter_id, content)

        # Assert
        self.assertIn("For Beginners:", result)
        self.assertIn(content, result)

    def test_get_personalized_content_for_advanced_user(self):
        """Test getting personalized content for an advanced user"""
        # Arrange
        user_id = "test-user"
        chapter_id = "test-chapter"
        content = "This is the original content."

        # Mock user query
        mock_user = Mock()
        mock_user.background = "expert"
        mock_user.preferences = None
        self.mock_db_session.query.return_value.filter.return_value.first.return_value = mock_user

        # Act
        result = self.personalization_service.get_personalized_content(user_id, chapter_id, content)

        # Assert
        self.assertIn("Advanced insight:", result)
        self.assertIn(content, result)

    def test_get_personalized_content_for_visual_learner(self):
        """Test getting personalized content for a visual learner"""
        # Arrange
        user_id = "test-user"
        chapter_id = "test-chapter"
        content = "This is the original content."

        # Mock user query
        mock_user = Mock()
        mock_user.background = "intermediate"
        mock_user.preferences = "visual learning"
        self.mock_db_session.query.return_value.filter.return_value.first.return_value = mock_user

        # Act
        result = self.personalization_service.get_personalized_content(user_id, chapter_id, content)

        # Assert
        self.assertIn("diagrams and visual aids", result.lower())
        self.assertIn(content, result)

    def test_get_personalized_content_no_user(self):
        """Test getting personalized content when user doesn't exist"""
        # Arrange
        user_id = "nonexistent-user"
        chapter_id = "test-chapter"
        content = "This is the original content."

        # Mock user query returning None
        self.mock_db_session.query.return_value.filter.return_value.first.return_value = None

        # Act
        result = self.personalization_service.get_personalized_content(user_id, chapter_id, content)

        # Assert
        # Should return original content when user not found
        self.assertEqual(result, content)

    def test_get_reading_time_estimate_default(self):
        """Test reading time estimate with default settings"""
        # Arrange
        user_id = "test-user"
        content = "This is a sample content with several words for testing purposes."

        # Mock user query
        mock_user = Mock()
        mock_user.preferences = None
        self.mock_db_session.query.return_value.filter.return_value.first.return_value = mock_user

        # Act
        result = self.personalization_service.get_reading_time_estimate(user_id, content)

        # Assert
        self.assertIn("word_count", result)
        self.assertIn("estimated_minutes", result)
        self.assertIn("reading_speed_wpm", result)
        self.assertGreater(result["word_count"], 0)


if __name__ == '__main__':
    unittest.main()