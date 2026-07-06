from dataclasses import dataclass, field

from app.extraction.job_link import JobLink


@dataclass
class JobLinkResult:
    """Stores the result of job link extraction and validation."""

    links: list[JobLink] = field(default_factory=list)

    rejected_links: list[JobLink] = field(default_factory=list)

    total_found: int = 0

    total_rejected: int = 0
