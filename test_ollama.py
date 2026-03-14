import requests

url = "http://127.0.0.1:11434/api/generate"
payload = {
    "model": "mistral",
    "prompt": "Say hello",
    "stream": False
}

response = requests.post(url, json=payload, timeout=30)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
