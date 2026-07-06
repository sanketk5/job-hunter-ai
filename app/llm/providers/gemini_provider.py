from google import genai

from app.core.config import settings
from app.llm.base import BaseLLM


class GeminiProvider(BaseLLM):
    """Provides LLM inference through the Google Gemini API."""

    def __init__(self):
        """Initialize the Gemini API client."""

        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)

    def generate(self, prompt: str) -> str:
        """Send a prompt to Gemini and return the generated text response."""

        response = self.client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )

        return response.text
