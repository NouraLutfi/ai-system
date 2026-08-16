from .base import AIProvider
import httpx


class OpenAIProvider(AIProvider):

    def __init__(
        self,
        api_key: str,
        model: str,
        timeout: float,
        base_url: str = "https://api.openai.com",
    ):
        self._client = httpx.Client(
            base_url=base_url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )
        self._model = model

    def generate(self, prompt: str) -> str:
        response = self._client.post(
            "/v1/responses", json={"model": self._model, "input": prompt}
        )
        response.raise_for_status()

        data = response.json()

        return data["output"][0]["content"][0]["text"]
