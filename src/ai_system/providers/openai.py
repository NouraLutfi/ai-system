from .base import AIProvider


class OpenAIProvider(AIProvider):

    def generate(self, prompt):
        return f"OpenAI provider response to {prompt}"
