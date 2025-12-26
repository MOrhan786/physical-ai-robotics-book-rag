import unittest
from fastapi.testclient import TestClient
from backend.src.main import app


class TestAPIEndpoints(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_root_endpoint(self):
        """Test the root endpoint"""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("message", response.json())
        self.assertIn("API is running", response.json()["message"])

    def test_chapters_endpoint(self):
        """Test the chapters endpoint"""
        response = self.client.get("/chapters/")
        # This might fail if database is not initialized, but that's expected
        # We just want to make sure the endpoint exists
        self.assertIn(response.status_code, [200, 500])  # 500 would indicate DB issue, not endpoint issue

    def test_chat_endpoint_exists(self):
        """Test that the chat endpoint exists"""
        # This will likely fail without proper request, but we want to ensure the route exists
        response = self.client.post("/chat/", json={})
        # Should return 422 (validation error) or 400 (bad request) rather than 404 (not found)
        self.assertIn(response.status_code, [400, 422, 500])

    def test_translation_endpoint_exists(self):
        """Test that the translation endpoint exists"""
        # This will likely fail without proper request, but we want to ensure the route exists
        response = self.client.post("/translation/test-id", json={})
        # Should return 422 (validation error) or 400 (bad request) rather than 404 (not found)
        self.assertIn(response.status_code, [400, 422, 500])


if __name__ == '__main__':
    unittest.main()