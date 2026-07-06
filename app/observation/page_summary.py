from dataclasses import dataclass

from app.observation.interactive_element import InteractiveElement
from app.observation.job_detection_result import JobDetectionResult


@dataclass
class PageSummary:
    """Stores the compact observation of a browser page."""

    title: str

    url: str

    elements: list[InteractiveElement]

    headings: list[str]

    job_detection: JobDetectionResult
