from dataclasses import dataclass, field


@dataclass
class JobLink:
    """Represents a discovered individual job posting link."""

    title: str

    url: str

    sources: set[str] = field(default_factory=set)

    confidence_score: int = 0

    validation_signals: list[str] = field(default_factory=list)
