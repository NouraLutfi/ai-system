from .base import AIProvider


class AnthropicProvider(AIProvider):

    def generate(self, prompt):
        return f"Anthropic provider response to {prompt}"
