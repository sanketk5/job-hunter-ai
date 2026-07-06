from dataclasses import dataclass, field

from app.extraction.job_link import JobLink


@dataclass
class JobCollectionResult:
    """Stores jobs and metadata collected across dynamic listing states."""

    links: list[JobLink] = field(default_factory=list)

    total_found: int = 0

    iterations: int = 0

    stop_reason: str = ""
