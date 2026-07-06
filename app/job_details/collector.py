from app.extraction.job_link import JobLink

from app.job_details.collection_result import (
    JobDetailCollectionResult,
)

from app.job_details.engine import JobDetailEngine


class JobDetailCollector:
    """Collects raw job details from multiple individual job links."""

    def __init__(
        self,
        maximum_jobs: int = 20,
    ):
        """Initialize job detail collection limits and dependencies."""

        self.maximum_jobs = maximum_jobs

        self.engine = JobDetailEngine()

    def collect(
        self,
        browser,
        job_links: list[JobLink],
    ) -> JobDetailCollectionResult:
        """Extract raw job details from multiple job links."""

        successful_jobs = []

        failures = []

        selected_jobs = job_links[: self.maximum_jobs]

        for index, job_link in enumerate(
            selected_jobs,
            start=1,
        ):

            print(f"""
                JOB DETAIL EXTRACTION: {index}/{len(selected_jobs)}
                TITLE: {job_link.title}
                URL: {job_link.url}
            """)

            result = self.engine.extract(
                browser=browser,
                job_link=job_link,
            )

            if result.success:

                successful_jobs.append(result.job)

                continue

            failures.append(
                {
                    "title": job_link.title,
                    "url": job_link.url,
                    "reason": result.reason,
                }
            )

        return JobDetailCollectionResult(
            jobs=successful_jobs,
            failures=failures,
            total_successful=len(successful_jobs),
            total_failed=len(failures),
        )
