from app.job_processing.model import StructuredJob

from app.matching.experience_matcher import (
    ExperienceMatcher,
)

from app.matching.location_matcher import (
    LocationMatcher,
)

from app.matching.match_result import (
    JobMatchResult,
)

from app.matching.profile import CandidateProfile

from app.matching.skill_matcher import (
    SkillMatcher,
)


class CandidateJobMatcher:
    """Calculates candidate compatibility with structured jobs."""

    def __init__(
        self,
        minimum_score: int = 60,
    ):
        """Initialize matching dependencies and score threshold."""

        self.minimum_score = minimum_score

        self.skill_matcher = SkillMatcher()

        self.experience_matcher = ExperienceMatcher()

        self.location_matcher = LocationMatcher()

    def match(
        self,
        job: StructuredJob,
        profile: CandidateProfile,
    ) -> JobMatchResult:
        """Calculate candidate compatibility with a job."""

        skill_score, matched_skills = self.skill_matcher.calculate(
            candidate_skills=profile.skills,
            job_skills=job.skills,
        )

        experience_score = self.experience_matcher.calculate(
            candidate_experience=(profile.experience_years),
            required_experience=job.experience,
        )

        location_score = self.location_matcher.calculate(
            job_location=job.location,
            remote_status=job.remote_status,
            preferred_locations=(profile.preferred_locations),
            accepts_remote=(profile.accepts_remote),
        )

        total_score = skill_score + experience_score + location_score

        reasons = self._build_reasons(
            matched_skills=matched_skills,
            skill_score=skill_score,
            experience_score=experience_score,
            location_score=location_score,
        )

        return JobMatchResult(
            job=job,
            match_score=total_score,
            skill_score=skill_score,
            experience_score=experience_score,
            location_score=location_score,
            matched_skills=matched_skills,
            reasons=reasons,
        )

    def is_relevant(
        self,
        result: JobMatchResult,
    ) -> bool:
        """Return whether a match satisfies the minimum score."""

        return result.match_score >= self.minimum_score

    def _build_reasons(
        self,
        matched_skills: list[str],
        skill_score: int,
        experience_score: int,
        location_score: int,
    ) -> list[str]:
        """Build human-readable explanations for a match result."""

        reasons = []

        if matched_skills:

            reasons.append("Matched skills: " + ", ".join(matched_skills))

        reasons.append(f"Skill compatibility: " f"{skill_score}/40")

        reasons.append(f"Experience compatibility: " f"{experience_score}/30")

        reasons.append(f"Location compatibility: " f"{location_score}/30")

        return reasons
