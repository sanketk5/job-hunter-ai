from dataclasses import dataclass, field

from app.ats.provider import ATSProvider


@dataclass
class ATSDetectionResult:
    """Stores the detected ATS provider and supporting evidence."""

    provider: ATSProvider

    confidence_score: int

    signals: list[str] = field(default_factory=list)
