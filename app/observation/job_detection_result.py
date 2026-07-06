from dataclasses import dataclass, field


@dataclass
class JobDetectionResult:
    """Stores the result and evidence of job listing page detection."""

    is_job_listing: bool

    confidence_score: int

    signals: list[str] = field(default_factory=list)
