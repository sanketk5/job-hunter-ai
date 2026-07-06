from abc import ABC
from abc import abstractmethod


class BaseLLM(ABC):
    """Defines the common interface implemented by all LLM providers."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate a text response for the supplied prompt."""

        pass
