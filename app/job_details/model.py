from dataclasses import dataclass


@dataclass
class JobDetail:
    """Represents raw information extracted from an individual job page."""

    title: str

    url: str

    description: str
