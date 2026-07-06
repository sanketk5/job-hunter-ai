from dataclasses import dataclass, field


@dataclass
class CandidateProfile:
    """Represents candidate information and job preferences."""

    skills: list[str] = field(default_factory=list)

    experience_years: float = 0.0

    preferred_locations: list[str] = field(default_factory=list)

    accepts_remote: bool = True

    target_keywords: list[str] = field(default_factory=list)

    excluded_keywords: list[str] = field(default_factory=list)
