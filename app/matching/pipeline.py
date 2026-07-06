from app.job_processing.model import StructuredJob

from app.matching.matcher import (
    CandidateJobMatcher,
)

from app.matching.match_result import (
    JobMatchResult,
)

from app.matching.profile import CandidateProfile


class JobMatchingPipeline:
    """Matches and ranks structured jobs against a candidate profile."""

    def __init__(
        self,
        minimum_score: int = 60,
    ):
        """Initialize matching dependencies."""

        self.matcher = CandidateJobMatcher(minimum_score=minimum_score)

    def process(
        self,
        jobs: list[StructuredJob],
        profile: CandidateProfile,
    ) -> list[JobMatchResult]:
        """Match, filter, and rank jobs by compatibility."""

        relevant_matches = []

        for job in jobs:

            match_result = self.matcher.match(
                job=job,
                profile=profile,
            )

            if not self.matcher.is_relevant(match_result):
                continue

            relevant_matches.append(match_result)

        relevant_matches.sort(
            key=lambda result: result.match_score,
            reverse=True,
        )

        return relevant_matches
