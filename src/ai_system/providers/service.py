from .base import AIProvider


def answer_question(provider: AIProvider, prompt: str) -> str:
    return provider.generate(prompt)
