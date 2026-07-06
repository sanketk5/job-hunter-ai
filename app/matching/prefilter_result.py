from dataclasses import dataclass, field

from app.extraction.job_link import JobLink


@dataclass
class JobPreFilterResult:
    """Stores accepted and rejected jobs from early relevance filtering."""

    accepted_jobs: list[JobLink] = field(default_factory=list)

    rejected_jobs: list[JobLink] = field(default_factory=list)
