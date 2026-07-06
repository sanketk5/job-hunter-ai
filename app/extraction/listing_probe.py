from dataclasses import dataclass, field

from app.extraction.job_link import JobLink
from app.extraction.job_link_engine import JobLinkEngine


@dataclass
class JobListingProbeResult:
    """Stores the result of probing a page for extractable job links."""

    is_probable_listing: bool

    jobs: list[JobLink] = field(default_factory=list)

    confidence_score: int = 0

    signals: list[str] = field(default_factory=list)


class JobListingProbe:
    """Determines whether a page is likely a job listing using extraction evidence."""

    def __init__(
        self,
        minimum_jobs: int = 2,
    ):
        """Initialize job listing probe dependencies and thresholds."""

        self.minimum_jobs = minimum_jobs

        self.job_link_engine = JobLinkEngine()

    def probe(
        self,
        page,
    ) -> JobListingProbeResult:
        """Probe the current page for validated job links."""

        extraction_result = self.job_link_engine.extract(page)

        jobs = extraction_result.links

        total_jobs = len(jobs)

        if total_jobs >= self.minimum_jobs:

            return JobListingProbeResult(
                is_probable_listing=True,
                jobs=jobs,
                confidence_score=self._calculate_confidence(total_jobs),
                signals=[
                    (
                        f"{total_jobs} validated job links "
                        f"were extracted from the page."
                    )
                ],
            )

        return JobListingProbeResult(
            is_probable_listing=False,
            jobs=jobs,
            confidence_score=0,
            signals=[],
        )

    def _calculate_confidence(
        self,
        total_jobs: int,
    ) -> int:
        """Calculate listing confidence from extracted job count."""

        if total_jobs >= 10:
            return 100

        if total_jobs >= 5:
            return 90

        if total_jobs >= 3:
            return 80

        return 70
