from dataclasses import dataclass
from typing import Optional


@dataclass
class InteractiveElement:
    """Represents an interactive webpage element visible to the agent."""

    id: str

    text: str

    tag: str

    href: Optional[str]

    role: Optional[str]

    def get_identity(self) -> str:
        """Return a stable identity for tracking the element across observations."""

        normalized_text = " ".join(self.text.lower().split())

        normalized_href = (self.href or "").lower().strip()

        return f"{normalized_text}|" f"{normalized_href}"
