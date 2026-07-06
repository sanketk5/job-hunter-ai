from dataclasses import dataclass, field


@dataclass
class JobLinkValidationResult:
    """Stores the result of validating a probable job link."""

    is_valid: bool

    confidence_score: int

    signals: list[str] = field(default_factory=list)
