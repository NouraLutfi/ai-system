from fastapi import FastAPI
from src.ai_system.common.config import settings

app = FastAPI()


@app.get("/")
def health_check():
    return {
        "status": "ok!",
        "provider": settings.ai_provider,
        "timeout": settings.ai_timeout,
    }
