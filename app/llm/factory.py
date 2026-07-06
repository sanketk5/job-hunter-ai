from app.core.config import settings

from app.llm.providers.groq_provider import GroqProvider
from app.llm.providers.gemini_provider import GeminiProvider


class LLMFactory:

    @staticmethod
    def create():

        if settings.LLM_PROVIDER == "groq":
            return GroqProvider()

        elif settings.LLM_PROVIDER == "gemini":
            return GeminiProvider()

        raise Exception("Unsupported provider")
