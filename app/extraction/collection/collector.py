from app.extraction.collection.dynamic_loader import (
    DynamicJobLoader,
)

from app.extraction.collection.page_state import (
    JobListingPageState,
)

from app.extraction.collection.result import (
    JobCollectionResult,
)

from app.extraction.job_link import JobLink
from app.extraction.job_link_engine import JobLinkEngine


class JobListingCollector:
    """Collects jobs across pagination and dynamically loaded listing states."""

    def __init__(
        self,
        max_iterations: int = 20,
        maximum_stale_iterations: int = 2,
    ):
        """Initialize collection dependencies and safety limits."""

        self.max_iterations = max_iterations

        self.maximum_stale_iterations = maximum_stale_iterations

        self.job_link_engine = JobLinkEngine()

        self.dynamic_loader = DynamicJobLoader()

        self.page_state = JobListingPageState()

    def collect(
        self,
        page,
    ) -> JobCollectionResult:
        """Collect unique jobs across all reachable listing states."""

        collected_jobs = {}

        visited_states = set()

        stale_iterations = 0

        for iteration in range(
            1,
            self.max_iterations + 1,
        ):

            extraction_result = self.job_link_engine.extract(page)

            new_jobs_count = self._merge_jobs(
                collected_jobs,
                extraction_result.links,
            )

            fingerprint = self.page_state.create_fingerprint(
                page=page,
                job_urls=[job.url for job in extraction_result.links],
            )

            print(f"""
JOB COLLECTION ITERATION: {iteration}
CURRENT URL: {page.url}
VISIBLE VALID JOBS: {extraction_result.total_found}
NEW JOBS: {new_jobs_count}
TOTAL UNIQUE JOBS: {len(collected_jobs)}
""")

            if fingerprint in visited_states:

                return self._create_result(
                    collected_jobs=collected_jobs,
                    iterations=iteration,
                    stop_reason="Repeated listing state detected.",
                )

            visited_states.add(fingerprint)

            if new_jobs_count == 0:

                stale_iterations += 1

            else:

                stale_iterations = 0

            if stale_iterations >= self.maximum_stale_iterations:

                return self._create_result(
                    collected_jobs=collected_jobs,
                    iterations=iteration,
                    stop_reason="No new jobs discovered.",
                )

            action_performed = self._reveal_more_jobs(page)

            if not action_performed:

                return self._create_result(
                    collected_jobs=collected_jobs,
                    iterations=iteration,
                    stop_reason="No additional job loading action available.",
                )

        return self._create_result(
            collected_jobs=collected_jobs,
            iterations=self.max_iterations,
            stop_reason="Maximum collection iterations reached.",
        )

    def _reveal_more_jobs(
        self,
        page,
    ) -> bool:
        """Try supported techniques for revealing additional jobs."""

        if self.dynamic_loader.load_more(page):
            return True

        if self.dynamic_loader.go_to_next_page(page):
            return True

        return self.dynamic_loader.scroll(page)

    def _merge_jobs(
        self,
        collected_jobs: dict[str, JobLink],
        jobs: list[JobLink],
    ) -> int:
        """Merge newly discovered jobs and return the number added."""

        new_jobs_count = 0

        for job in jobs:

            normalized_url = job.url.lower().rstrip("/")

            if normalized_url not in collected_jobs:

                collected_jobs[normalized_url] = job

                new_jobs_count += 1

                continue

            existing_job = collected_jobs[normalized_url]

            existing_job.sources.update(job.sources)

            existing_job.validation_signals = list(
                set(existing_job.validation_signals + job.validation_signals)
            )

            existing_job.confidence_score = max(
                existing_job.confidence_score,
                job.confidence_score,
            )

        return new_jobs_count

    def _create_result(
        self,
        collected_jobs: dict[str, JobLink],
        iterations: int,
        stop_reason: str,
    ) -> JobCollectionResult:
        """Create the final job collection result."""

        links = list(collected_jobs.values())

        return JobCollectionResult(
            links=links,
            total_found=len(links),
            iterations=iterations,
            stop_reason=stop_reason,
        )
