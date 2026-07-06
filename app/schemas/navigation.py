from typing import Literal

from pydantic import BaseModel


class NavigationDecision(BaseModel):
    """Represents a validated navigation decision returned by an LLM."""

    action: Literal["click", "scroll", "wait", "stop"]

    element_id: str | None = None

    reason: str
