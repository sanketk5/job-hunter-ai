import re
from urllib.parse import urljoin

from app.extraction.job_link import JobLink
from app.extraction.strategies.base import JobLinkExtractionStrategy


class URLPatternStrategy(JobLinkExtractionStrategy):
    """Extracts job links using common individual job URL patterns."""

    JOB_URL_PATTERNS = [
        r"/jobs?/\d+",
        r"/positions?/\d+",
        r"/openings?/\d+",
        r"/careers?/\d+",
        r"/jobs?/[^/?#]+",
        r"/positions?/[^/?#]+",
        r"/openings?/[^/?#]+",
    ]
    JOB_PATH_KEYWORDS = {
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
    }
    EXCLUDED_PATHS = {
        "search",
        "all",
        "open",
        "list",
        "positions",
        "jobs",
    }

    def extract(self, page) -> list[JobLink]:
        """Extract links matching common individual job URL patterns."""

        discovered_links = []

        links = page.locator("a")

        count = links.count()

        for index in range(count):

            locator = links.nth(index)

            try:

                if not locator.is_visible():
                    continue

                title = locator.inner_text().strip()

                href = locator.get_attribute("href")

                if not title or not href:
                    continue

                absolute_url = urljoin(
                    page.url,
                    href,
                )

                if not self._is_probable_job_url(absolute_url):
                    continue

                discovered_links.append(
                    JobLink(
                        title=title,
                        url=absolute_url,
                    )
                )

            except Exception:

                continue

        return discovered_links

    def _is_probable_job_url(
        self,
        url: str,
    ) -> bool:
        """Return whether a URL resembles an individual job posting."""

        normalized_url = url.lower().rstrip("/")

        path_without_query = normalized_url.split("?")[0].split("#")[0]

        path_segments = [
            segment for segment in path_without_query.split("/") if segment
        ]

        if not path_segments:
            return False

        final_path_segment = path_segments[-1]

        if final_path_segment in self.EXCLUDED_PATHS:
            return False

        if any(
            re.search(
                pattern,
                normalized_url,
            )
            for pattern in self.JOB_URL_PATTERNS
        ):
            return True

        return self._has_job_path_structure(path_segments)

    def _has_job_path_structure(
        self,
        path_segments: list[str],
    ) -> bool:
        """Return whether URL path segments resemble an individual job URL."""

        for index, segment in enumerate(path_segments):

            if segment not in self.JOB_PATH_KEYWORDS:
                continue

            has_detail_segment = index + 1 < len(path_segments)

            if not has_detail_segment:
                continue

            detail_segment = path_segments[index + 1]

            if detail_segment in self.EXCLUDED_PATHS:
                continue

            if len(detail_segment) < 3:
                continue

            return True

        return False
