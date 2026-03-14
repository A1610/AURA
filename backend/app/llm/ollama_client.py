import requests


class OllamaClient:
    def __init__(self, base_url: str = "http://127.0.0.1:11434"):
        self.base_url = base_url

    def generate(self, prompt: str, model: str = "mistral") -> str:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            url,
            json=payload,
            timeout=60
        )

        response.raise_for_status()
        data = response.json()

        return data.get("response", "")
