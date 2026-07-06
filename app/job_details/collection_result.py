from dataclasses import dataclass, field

from app.job_details.model import JobDetail


@dataclass
class JobDetailCollectionResult:
    """Stores successful and failed job detail extraction results."""

    jobs: list[JobDetail] = field(default_factory=list)

    failures: list[dict] = field(default_factory=list)

    total_successful: int = 0

    total_failed: int = 0
