import json
import re
from urllib.parse import urlparse

from app.observation.job_detection_result import JobDetectionResult


class JobDetector:
    """Detects job listing pages using multiple independent signals."""

    URL_KEYWORDS = [
        "jobs",
        "positions",
        "open-roles",
        "openings",
        "opportunities",
        "vacancies",
    ]

    TITLE_KEYWORDS = [
        "jobs",
        "positions",
        "open roles",
        "open positions",
        "job search",
        "careers",
        "vacancies",
    ]

    JOB_TEXT_KEYWORDS = [
        "software engineer",
        "developer",
        "manager",
        "analyst",
        "designer",
        "specialist",
        "architect",
        "consultant",
        "director",
        "intern",
    ]

    CONTROL_KEYWORDS = [
        "search jobs",
        "search positions",
        "filter jobs",
        "filter positions",
        "department",
        "location",
        "team",
    ]

    LISTING_THRESHOLD = 60

    def detect(self, page) -> JobDetectionResult:
        """Analyze the current page and return job listing confidence."""

        score = 0
        signals = []

        url_score = self._detect_url_signal(page.url)

        if url_score:
            score += url_score

            signals.append("Job listing URL pattern detected.")

        title_score = self._detect_title_signal(page.title())

        if title_score:
            score += title_score

            signals.append("Job listing page title detected.")

        job_link_count = self._count_probable_job_links(page)

        if job_link_count >= 5:
            score += 35

            signals.append(f"{job_link_count} probable job links detected.")

        elif job_link_count >= 2:
            score += 20

            signals.append(f"{job_link_count} probable job links detected.")

        if self._detect_job_controls(page):
            score += 20

            signals.append("Job search or filtering controls detected.")

        if self._detect_structured_job_data(page):
            score += 30

            signals.append("Structured JobPosting data detected.")

        score = min(
            score,
            100,
        )

        return JobDetectionResult(
            is_job_listing=(score >= self.LISTING_THRESHOLD),
            confidence_score=score,
            signals=signals,
        )

    def _detect_url_signal(self, url: str) -> int:
        """Return a score when the URL resembles a job listing page."""

        parsed_url = urlparse(url)

        path = parsed_url.path.lower()

        for keyword in self.URL_KEYWORDS:

            if keyword in path:
                return 25

        return 0

    def _detect_title_signal(self, title: str) -> int:
        """Return a score when the page title resembles job listings."""

        normalized_title = title.lower()

        for keyword in self.TITLE_KEYWORDS:

            if keyword in normalized_title:
                return 15

        return 0

    def _count_probable_job_links(self, page) -> int:
        """Count visible links that appear to represent individual jobs."""

        links = page.locator("a")

        count = links.count()

        probable_job_links = 0

        for index in range(count):

            locator = links.nth(index)

            try:

                if not locator.is_visible():
                    continue

                text = locator.inner_text().strip().lower()

                href = (locator.get_attribute("href") or "").lower()

                if self._looks_like_job_link(
                    text,
                    href,
                ):
                    probable_job_links += 1

            except Exception:

                continue

        return probable_job_links

    def _looks_like_job_link(
        self,
        text: str,
        href: str,
    ) -> bool:
        """Return whether a link resembles an individual job posting."""

        if not text or not href:
            return False

        has_job_text = any(keyword in text for keyword in self.JOB_TEXT_KEYWORDS)

        has_job_url = bool(
            re.search(
                r"/(jobs?|positions?|openings?)/[^/]+",
                href,
            )
        )

        return has_job_text or has_job_url

    def _detect_job_controls(self, page) -> bool:
        """Detect visible job search and filtering controls."""

        visible_text = page.locator("body").inner_text().lower()

        matches = sum(1 for keyword in self.CONTROL_KEYWORDS if keyword in visible_text)

        return matches >= 2

    def _detect_structured_job_data(self, page) -> bool:
        """Detect JobPosting JSON-LD structured data."""

        scripts = page.locator('script[type="application/ld+json"]')

        count = scripts.count()

        for index in range(count):

            script = scripts.nth(index)

            try:

                content = script.inner_text()

                data = json.loads(content)

                if self._contains_job_posting(data):
                    return True

            except (
                json.JSONDecodeError,
                TypeError,
            ):
                continue

        return False

    def _contains_job_posting(
        self,
        data,
    ) -> bool:
        """Recursively search JSON-LD data for JobPosting objects."""

        if isinstance(
            data,
            dict,
        ):

            if data.get("@type") == "JobPosting":
                return True

            return any(self._contains_job_posting(value) for value in data.values())

        if isinstance(
            data,
            list,
        ):

            return any(self._contains_job_posting(item) for item in data)

        return False
