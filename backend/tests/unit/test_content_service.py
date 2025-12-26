import unittest
from unittest.mock import Mock, MagicMock
from sqlalchemy.orm import Session
from backend.src.models.chapter import Chapter
from backend.src.services.content_service import ContentService


class TestContentService(unittest.TestCase):
    def setUp(self):
        self.mock_db_session = Mock(spec=Session)
        self.content_service = ContentService(self.mock_db_session)

    def test_create_chapter(self):
        """Test creating a new chapter"""
        # Arrange
        title = "Test Chapter"
        module = "TEST"
        content = "This is test content"

        # Mock the database operations
        mock_chapter = Chapter(id="test-id", title=title, module=module, content=content)
        self.mock_db_session.add.return_value = None
        self.mock_db_session.commit.return_value = None
        self.mock_db_session.refresh.return_value = None

        # Act
        result = self.content_service.create_chapter(title, module, content)

        # Assert
        self.mock_db_session.add.assert_called_once()
        self.mock_db_session.commit.assert_called_once()
        self.mock_db_session.refresh.assert_called_once()
        self.assertEqual(result.title, title)
        self.assertEqual(result.module, module)
        self.assertEqual(result.content, content)

    def test_update_chapter(self):
        """Test updating an existing chapter"""
        # Arrange
        chapter_id = "test-id"
        new_title = "Updated Title"

        mock_chapter = Chapter(id=chapter_id, title="Old Title", module="TEST", content="Old content")
        self.mock_db_session.query.return_value.filter.return_value.first.return_value = mock_chapter

        # Act
        result = self.content_service.update_chapter(chapter_id, title=new_title)

        # Assert
        self.mock_db_session.query.assert_called()
        self.assertEqual(result.title, new_title)
        self.mock_db_session.commit.assert_called_once()

    def test_generate_ros2_chapter(self):
        """Test generating ROS2 chapter content"""
        # Act
        content = self.content_service.generate_ros2_chapter()

        # Assert
        self.assertIn("ROS 2", content)
        self.assertIn("Robot Operating System", content)

    def test_generate_digital_twin_chapter(self):
        """Test generating Digital Twin chapter content"""
        # Act
        content = self.content_service.generate_digital_twin_chapter()

        # Assert
        self.assertIn("Digital Twin", content)
        self.assertIn("Gazebo", content)

    def test_generate_ai_robot_brain_chapter(self):
        """Test generating AI-Robot Brain chapter content"""
        # Act
        content = self.content_service.generate_ai_robot_brain_chapter()

        # Assert
        self.assertIn("AI-Robot Brain", content)
        self.assertIn("NVIDIA Isaac", content)

    def test_generate_vla_chapter(self):
        """Test generating VLA chapter content"""
        # Act
        content = self.content_service.generate_vla_chapter()

        # Assert
        self.assertIn("Vision-Language-Action", content)
        self.assertIn("VLA", content)

    def test_generate_all_chapters(self):
        """Test generating all 4 textbook chapters"""
        # Arrange
        self.mock_db_session.add.return_value = None
        self.mock_db_session.commit.return_value = None
        self.mock_db_session.refresh.return_value = None

        # Act
        chapters = self.content_service.generate_all_chapters()

        # Assert
        self.assertEqual(len(chapters), 4)
        titles = [ch.title for ch in chapters]
        expected_titles = [
            "The Robotic Nervous System (ROS 2)",
            "The Digital Twin (Gazebo & Unity)",
            "The AI-Robot Brain (NVIDIA Isaac™)",
            "Vision-Language-Action (VLA)"
        ]
        for expected_title in expected_titles:
            self.assertIn(expected_title, titles)


if __name__ == '__main__':
    unittest.main()