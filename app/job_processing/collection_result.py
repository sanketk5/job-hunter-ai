from dataclasses import dataclass, field

from app.job_processing.model import StructuredJob


@dataclass
class JobProcessingCollectionResult:
    """Stores successful and failed structured job processing results."""

    jobs: list[StructuredJob] = field(default_factory=list)

    failures: list[dict] = field(default_factory=list)

    total_successful: int = 0

    total_failed: int = 0
