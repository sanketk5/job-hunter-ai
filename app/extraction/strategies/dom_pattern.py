from collections import Counter
from urllib.parse import urljoin
from urllib.parse import urlparse

from app.extraction.job_link import JobLink
from app.extraction.strategies.base import JobLinkExtractionStrategy


class DOMPatternStrategy(JobLinkExtractionStrategy):
    """Extracts probable job links using repeated URL structure patterns."""

    MINIMUM_PATTERN_COUNT = 3

    def extract(self, page) -> list[JobLink]:
        """Extract links whose URL structures repeatedly occur on the page."""

        candidates = self._collect_candidates(page)

        path_patterns = Counter(
            self._get_path_pattern(candidate.url) for candidate in candidates
        )

        repeated_patterns = {
            pattern
            for pattern, count in path_patterns.items()
            if count >= self.MINIMUM_PATTERN_COUNT
        }

        return [
            candidate
            for candidate in candidates
            if self._get_path_pattern(candidate.url) in repeated_patterns
        ]

    def _collect_candidates(
        self,
        page,
    ) -> list[JobLink]:
        """Collect visible links that may represent repeated job entries."""

        candidates = []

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

                candidates.append(
                    JobLink(
                        title=title,
                        url=absolute_url,
                    )
                )

            except Exception:

                continue

        return candidates

    def _get_path_pattern(
        self,
        url: str,
    ) -> str:
        """Convert a URL path into a generalized structural pattern."""

        parsed_url = urlparse(url)

        segments = [segment for segment in parsed_url.path.split("/") if segment]

        if not segments:
            return "/"

        generalized_segments = []

        for segment in segments:

            if segment.isdigit():
                generalized_segments.append("{id}")

            else:
                generalized_segments.append(segment)

        return "/" + "/".join(generalized_segments)
