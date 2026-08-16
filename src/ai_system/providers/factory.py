from .base import AIProvider
from .openai import OpenAIProvider
from .anthropic import AnthropicProvider
from ai_system.common.config import AIProviderType, settings


def create_provider(providername: AIProviderType) -> AIProvider:
    if settings.ai_provider == AIProviderType.ANTHROPIC:
        return AnthropicProvider()
    if settings.ai_provider == AIProviderType.OPENAI:
        return OpenAIProvider(
            api_key=settings.openai.api_key,
            model=settings.openai.model,
            timeout=settings.openai.timeout,
        )
    raise ValueError(f"Unsupported AI provider : {providername}")
