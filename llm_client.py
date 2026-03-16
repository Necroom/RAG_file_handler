import requests
import os
from dotenv import load_dotenv

load_dotenv(".env")

class LLMClient:
    def __init__(self, api_key=None, model="openrouter/hunter-alpha"):
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        self.model = model
        self.url = "https://openrouter.ai/api/v1/chat/completions"

    def ask(self, prompt: str) -> str:
        response = requests.post(
            self.url,
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={
                "model": self.model,
                "messages": [{"role": "user", "content": prompt}]
            }
        )
        response.raise_for_status()  # бросает исключение если не 200
        return response.json()["choices"][0]["message"]["content"]