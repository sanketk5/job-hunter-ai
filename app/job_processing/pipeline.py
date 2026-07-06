from app.job_details.model import JobDetail

from app.job_processing.collection_result import (
    JobProcessingCollectionResult,
)

from app.job_processing.processor import (
    JobProcessor,
)


class JobProcessingPipeline:
    """Processes multiple raw jobs into normalized structured jobs."""

    def __init__(
        self,
        llm_client,
    ):
        """Initialize structured job processing dependencies."""

        self.processor = JobProcessor(llm_client=llm_client)

    def process(
        self,
        jobs: list[JobDetail],
    ) -> JobProcessingCollectionResult:
        """Process multiple raw job details without stopping on failures."""

        successful_jobs = []

        failures = []

        for index, job in enumerate(
            jobs,
            start=1,
        ):

            print(f"""
STRUCTURED JOB PROCESSING: {index}/{len(jobs)}
TITLE: {job.title}
""")

            result = self.processor.process(job)

            if result.success:

                successful_jobs.append(result.job)

                continue

            failures.append(
                {
                    "title": job.title,
                    "url": job.url,
                    "reason": result.reason,
                }
            )

        return JobProcessingCollectionResult(
            jobs=successful_jobs,
            failures=failures,
            total_successful=len(successful_jobs),
            total_failed=len(failures),
        )
