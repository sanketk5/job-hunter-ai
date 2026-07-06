import re
from urllib.parse import urlparse

from app.extraction.job_link import JobLink

from app.extraction.validation.result import (
    JobLinkValidationResult,
)


class JobLinkValidator:
    """Validates probable job links using multiple confidence signals."""

    JOB_TITLE_KEYWORDS = [
        "engineer",
        "developer",
        "manager",
        "analyst",
        "designer",
        "architect",
        "consultant",
        "specialist",
        "director",
        "intern",
        "scientist",
        "lead",
        "associate",
        "coordinator",
        "administrator",
    ]

    JOB_PATH_KEYWORDS = [
        "job",
        "jobs",
        "position",
        "positions",
        "opening",
        "openings",
        "vacancy",
        "vacancies",
        "role",
        "roles",
        "career",
        "careers",
    ]

    REJECTED_TITLE_KEYWORDS = [
        "view jobs",
        "all jobs",
        "search jobs",
        "job search",
        "open positions",
        "explore jobs",
        "careers",
        "learn more",
        "read more",
    ]

    REJECTED_PATH_SEGMENTS = {
        "search",
        "all",
        "departments",
        "teams",
        "locations",
        "categories",
    }

    VALIDATION_THRESHOLD = 50

    def validate(
        self,
        job_link: JobLink,
    ) -> JobLinkValidationResult:
        """Validate a job link and return its confidence score and evidence."""

        score = 0

        signals = []

        title = self._normalize_text(job_link.title)

        parsed_url = urlparse(job_link.url)

        path = parsed_url.path.lower()

        source_count = len(job_link.sources)

        if source_count >= 3:

            score += 40

            signals.append("Detected by at least three extraction strategies.")

        elif source_count == 2:

            score += 30

            signals.append("Detected by two extraction strategies.")

        elif source_count == 1:

            score += 10

            signals.append("Detected by one extraction strategy.")

        if self._has_job_title_signal(title):

            score += 30

            signals.append("Link text resembles a job title.")

        if self._has_job_path_signal(path):

            score += 20

            signals.append("URL path resembles a job posting URL.")

        if self._has_unique_job_identifier(path):

            score += 20

            signals.append("URL contains a probable unique job identifier.")

        if title in self.REJECTED_TITLE_KEYWORDS:

            score -= 50

            signals.append("Link text resembles a generic navigation link.")

        if self._has_rejected_path(path):

            score -= 30

            signals.append("URL resembles a generic listing or filter page.")

        score = max(
            0,
            min(score, 100),
        )

        return JobLinkValidationResult(
            is_valid=(score >= self.VALIDATION_THRESHOLD),
            confidence_score=score,
            signals=signals,
        )

    def _normalize_text(
        self,
        text: str,
    ) -> str:
        """Normalize text for reliable keyword comparison."""

        return " ".join(text.lower().split())

    def _has_job_title_signal(
        self,
        title: str,
    ) -> bool:
        """Return whether the link text resembles a job title."""

        return any(keyword in title for keyword in self.JOB_TITLE_KEYWORDS)

    def _has_job_path_signal(
        self,
        path: str,
    ) -> bool:
        """Return whether the URL path contains job-related segments."""

        segments = {segment for segment in path.split("/") if segment}

        return bool(segments.intersection(self.JOB_PATH_KEYWORDS))

    def _has_unique_job_identifier(
        self,
        path: str,
    ) -> bool:
        """Return whether the URL appears to contain a unique job identifier."""

        segments = [segment for segment in path.split("/") if segment]

        if not segments:
            return False

        final_segment = segments[-1]

        if final_segment.isdigit():

            return True

        if re.search(
            r"\d{4,}",
            final_segment,
        ):

            return True

        if "-" in final_segment and len(final_segment) >= 10:

            return True

        return False

    def _has_rejected_path(
        self,
        path: str,
    ) -> bool:
        """Return whether the URL resembles a generic non-job page."""

        segments = {segment for segment in path.split("/") if segment}

        return bool(segments.intersection(self.REJECTED_PATH_SEGMENTS))
