from app.observation.detectors.headings import HeadingDetector
from app.observation.detectors.interactive_elements import (
    InteractiveElementDetector,
)
from app.observation.detectors.jobs import JobDetector
from app.observation.page_summary import PageSummary


class DOMSummarizer:
    """Creates compact structured observations from browser pages."""

    def __init__(self):
        """Initialize all page observation detectors."""

        self.element_detector = InteractiveElementDetector()

        self.heading_detector = HeadingDetector()

        self.job_detector = JobDetector()

    def summarize(
        self,
        page,
    ) -> PageSummary:
        """Analyze a Playwright page and create a structured summary."""

        html = page.content()

        return PageSummary(
            title=page.title(),
            url=page.url,
            elements=self.element_detector.detect(page),
            headings=self.heading_detector.detect(html),
            job_detection=self.job_detector.detect(page),
        )
