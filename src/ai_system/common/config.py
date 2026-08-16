from pydantic_settings import BaseSettings, SettingsConfigDict
from enum import Enum
from typing import Annotated
from pydantic import Field, SecretStr, BaseModel


class AIProviderType(str, Enum):
    ANTHROPIC = "anthropic"
    OPENAI = "openai"
    GEMINI = "gemini"


class ProviderSettings(BaseModel):
    api_key: SecretStr
    timeout: Annotated[float, Field(ge=0)] = 30.0


class OpenAISettings(ProviderSettings):
    model: str = "gpt-5.6-luna"


class AnthropicSettings(ProviderSettings):
    model: str


class Settings(BaseSettings):
    ai_provider: AIProviderType

    openai: OpenAIsettings
    anthropic: AnthropicSettings

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
    )


settings = Settings()
