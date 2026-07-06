from dataclasses import dataclass, field

from app.job_processing.model import StructuredJob


@dataclass
class JobMatchResult:
    """Stores candidate-to-job matching scores and explanations."""

    job: StructuredJob

    match_score: int

    skill_score: int

    experience_score: int

    location_score: int

    matched_skills: list[str] = field(default_factory=list)

    reasons: list[str] = field(default_factory=list)
