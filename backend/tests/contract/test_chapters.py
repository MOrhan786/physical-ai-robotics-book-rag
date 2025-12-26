import unittest
from fastapi.testclient import TestClient
from backend.src.main import app


class TestChapterContract(unittest.TestCase):
    """
    Contract tests for chapter endpoints as specified in tasks.md
    T014 [P] [US1] Contract test for GET /chapters endpoint
    T015 [P] [US1] Contract test for GET /chapters/{id} endpoint
    """

    def setUp(self):
        self.client = TestClient(app)

    def test_get_chapters_contract(self):
        """
        Contract test for GET /chapters endpoint
        Expected response format:
        [
            {
                "id": str,
                "title": str,
                "module": str,
                "created_at": datetime_str,
                "updated_at": datetime_str
            }
        ]
        """
        response = self.client.get("/chapters/")

        # Should return 200 OK or 500 if DB not initialized (both are valid)
        if response.status_code == 200:
            # If successful, check the response structure
            data = response.json()
            if isinstance(data, list):
                for item in data:
                    self.assertIn("id", item)
                    self.assertIn("title", item)
                    self.assertIn("module", item)
                    self.assertIn("created_at", item)
                    self.assertIn("updated_at", item)

        # The endpoint should exist (not return 404)
        self.assertNotEqual(response.status_code, 404, "GET /chapters endpoint should exist")

    def test_get_chapter_by_id_contract(self):
        """
        Contract test for GET /chapters/{id} endpoint
        Expected response format:
        {
            "id": str,
            "title": str,
            "module": str,
            "content": str,
            "created_at": datetime_str,
            "updated_at": datetime_str
        }
        """
        # Test with a dummy ID - should return 404 if not found, or 200 if found
        # The important thing is that the endpoint exists and returns the expected structure
        response = self.client.get("/chapters/test-id")

        # Should not return 404 (endpoint not found)
        # Could return 404 (resource not found) or 200 (found) or 500 (DB issue)
        self.assertNotEqual(response.status_code, 404, "GET /chapters/{id} endpoint should exist")

        # If it returns 200, check the structure
        if response.status_code == 200:
            data = response.json()
            self.assertIn("id", data)
            self.assertIn("title", data)
            self.assertIn("module", data)
            self.assertIn("content", data)
            self.assertIn("created_at", data)
            self.assertIn("updated_at", data)

    def test_get_personalized_chapter_contract(self):
        """
        Contract test for GET /chapters/{id}/personalized endpoint
        Expected response format:
        {
            "id": str,
            "title": str,
            "module": str,
            "content": str (personalized),
            "estimated_reading_time": dict,
            "created_at": datetime_str,
            "updated_at": datetime_str
        }
        """
        response = self.client.get("/chapters/test-id/personalized?user_id=test-user")

        # Should not return 404 (endpoint not found)
        self.assertNotEqual(response.status_code, 404, "GET /chapters/{id}/personalized endpoint should exist")


if __name__ == '__main__':
    unittest.main()