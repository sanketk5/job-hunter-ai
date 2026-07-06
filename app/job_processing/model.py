from dataclasses import dataclass, field


@dataclass
class StructuredJob:
    """Represents normalized and relevant information about a job."""

    title: str

    url: str

    location: str | None = None

    remote_status: str | None = None

    employment_type: str | None = None

    experience: str | None = None

    skills: list[str] = field(default_factory=list)

    description_summary: str | None = None
