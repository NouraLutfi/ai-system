from .factory import create_provider
from .service import answer_question
from ai_system.common.config import settings

provider = create_provider(settings.ai_provider)

print(f"PROVIDER : {provider}")
