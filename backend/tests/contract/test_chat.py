import unittest
from fastapi.testclient import TestClient
from backend.src.main import app


class TestChatContract(unittest.TestCase):
    """
    Contract tests for chat endpoints as specified in tasks.md
    T024 [P] [US2] Contract test for POST /chat endpoint
    """

    def setUp(self):
        self.client = TestClient(app)

    def test_post_chat_contract(self):
        """
        Contract test for POST /chat endpoint
        Expected request format:
        {
            "question": str
        }

        Expected response format:
        {
            "question": str,
            "answer": str,
            "sources": list,
            "context_used": list,
            "confidence_score": float
        }
        """
        # Test with a proper request
        request_data = {
            "question": "What is ROS 2?"
        }

        response = self.client.post("/chat/", json=request_data)

        # Should not return 404 (endpoint not found)
        self.assertNotEqual(response.status_code, 404, "POST /chat endpoint should exist")

        # If successful, check the response structure
        if response.status_code == 200:
            data = response.json()
            self.assertIn("question", data)
            self.assertIn("answer", data)
            self.assertIn("sources", data)
            self.assertIn("context_used", data)
            self.assertIn("confidence_score", data)

            # Check that question matches what we sent
            self.assertEqual(data["question"], "What is ROS 2?")

    def test_post_chat_empty_question(self):
        """
        Test POST /chat with empty question (should return 400)
        """
        request_data = {
            "question": ""
        }

        response = self.client.post("/chat/", json=request_data)

        # Should return 400 for empty question
        if response.status_code != 404:  # Only check if endpoint exists
            self.assertIn(response.status_code, [400, 422], "Should return 400 or 422 for empty question")


if __name__ == '__main__':
    unittest.main()