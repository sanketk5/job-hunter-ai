from app.extraction.job_link import JobLink

from app.matching.prefilter_result import (
    JobPreFilterResult,
)

from app.matching.profile import CandidateProfile


class JobPreFilter:
    """Filters job links using inexpensive title-based relevance rules."""

    def filter(
        self,
        jobs: list[JobLink],
        profile: CandidateProfile,
    ) -> JobPreFilterResult:
        """Separate potentially relevant jobs from clearly irrelevant jobs."""

        accepted_jobs = []

        rejected_jobs = []

        for job in jobs:

            if self._is_relevant(
                job=job,
                profile=profile,
            ):

                accepted_jobs.append(job)

            else:

                rejected_jobs.append(job)

        return JobPreFilterResult(
            accepted_jobs=accepted_jobs,
            rejected_jobs=rejected_jobs,
        )

    def _is_relevant(
        self,
        job: JobLink,
        profile: CandidateProfile,
    ) -> bool:
        """Return whether a job title is potentially relevant."""

        normalized_title = job.title.lower()

        if self._contains_keyword(
            text=normalized_title,
            keywords=profile.excluded_keywords,
        ):

            return False

        if self._contains_keyword(
            text=normalized_title,
            keywords=profile.target_keywords,
        ):

            return True

        return False

    def _contains_keyword(
        self,
        text: str,
        keywords: list[str],
    ) -> bool:
        """Return whether text contains at least one configured keyword."""

        return any(keyword.lower() in text for keyword in keywords)
