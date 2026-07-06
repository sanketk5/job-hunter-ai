from dataclasses import dataclass, field

from app.ats.provider import ATSProvider
from app.extraction.job_link import JobLink


@dataclass
class ATSExtractionResult:
    """Stores the result of an ATS-specific job extraction attempt."""

    success: bool

    provider: ATSProvider

    jobs: list[JobLink] = field(default_factory=list)

    reason: str = ""
