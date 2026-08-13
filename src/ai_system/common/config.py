from pydantic_settings import BaseSettings, SettingsConfigDict
from enum import Enum
from typing import Annotated
from pydantic import Field


class AIProviderType(str, Enum):
    ANTHROPIC = "anthropic"
    OPENAI = "openai"
    GEMINI = "gemini"


class Settings(BaseSettings):
    ai_provider: AIProviderType
    ai_timeout: Annotated[float, Field(ge=0)] = 30.0

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
