import unittest
from unittest.mock import patch, MagicMock
from app.llm.ollama_client import OllamaClient


class TestOllamaClient(unittest.TestCase):

    def test_init_default(self):
        client = OllamaClient()
        self.assertEqual(client.base_url, "http://127.0.0.1:11434")

    def test_init_custom(self):
        custom_url = "http://custom:8080"
        client = OllamaClient(base_url=custom_url)
        self.assertEqual(client.base_url, custom_url)

    @patch('app.llm.ollama_client.requests.post')
    def test_generate_success(self, mock_post):
        # Mock the response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"response": "Hello, world!"}
        mock_post.return_value = mock_response

        client = OllamaClient()
        result = client.generate("Say hello", "mistral")

        # Assertions
        self.assertEqual(result, "Hello, world!")
        mock_post.assert_called_once_with(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "mistral",
                "prompt": "Say hello",
                "stream": False
            },
            timeout=60
        )

    @patch('app.llm.ollama_client.requests.post')
    def test_generate_failure_connection_error(self, mock_post):
        mock_post.side_effect = Exception("Connection failed")

        client = OllamaClient()
        with self.assertRaises(Exception):
            client.generate("Say hello")

    @patch('app.llm.ollama_client.requests.post')
    def test_generate_failure_bad_status(self, mock_post):
        mock_response = MagicMock()
        mock_response.status_code = 500
        mock_response.raise_for_status.side_effect = Exception("Server error")
        mock_post.return_value = mock_response

        client = OllamaClient()
        with self.assertRaises(Exception):
            client.generate("Say hello")

    @patch('app.llm.ollama_client.requests.post')
    def test_generate_custom_model(self, mock_post):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"response": "Custom response"}
        mock_post.return_value = mock_response

        client = OllamaClient()
        result = client.generate("Test", "custom-model")

        self.assertEqual(result, "Custom response")
        mock_post.assert_called_once_with(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "custom-model",
                "prompt": "Test",
                "stream": False
            },
            timeout=60
        )


if __name__ == '__main__':
    unittest.main()
