from .base import AIProvider
from .openai import OpenAIProvider
from .anthropic import AnthropicProvider


def create_provider(providername: str) -> AIProvider:
    if providername == "anthropic":
        return AnthropicProvider()
    if providername == "openai":
        return OpenAIProvider()
    return ValueError(f"Unsupported AI provider : {providername}")
