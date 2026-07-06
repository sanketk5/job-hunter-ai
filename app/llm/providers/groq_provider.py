from groq import Groq

from app.core.config import settings
from app.llm.base import BaseLLM


class GroqProvider(BaseLLM):
    """Provides LLM inference through the Groq API."""

    def __init__(self):
        """Initialize the Groq API client."""

        self.client = Groq(api_key=settings.GROQ_API_KEY)

    def generate(self, prompt: str) -> str:
        """Send a prompt to Groq and return the generated text response."""

        response = self.client.chat.completions.create(
            model=settings.LLM_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=0,
        )

        return response.choices[0].message.content
