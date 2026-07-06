import json

from app.extraction.job_link import JobLink
from app.extraction.strategies.base import JobLinkExtractionStrategy


class StructuredDataStrategy(JobLinkExtractionStrategy):
    """Extracts job links from JobPosting JSON-LD structured data."""

    def extract(self, page) -> list[JobLink]:
        """Extract job links from JSON-LD scripts on the page."""

        discovered_links = []

        scripts = page.locator('script[type="application/ld+json"]')

        count = scripts.count()

        for index in range(count):

            script = scripts.nth(index)

            try:

                content = script.inner_text()

                data = json.loads(content)

                self._extract_job_postings(
                    data,
                    discovered_links,
                )

            except (
                json.JSONDecodeError,
                TypeError,
            ):

                continue

        return discovered_links

    def _extract_job_postings(
        self,
        data,
        discovered_links: list[JobLink],
    ) -> None:
        """Recursively extract JobPosting objects from structured data."""

        if isinstance(data, dict):

            if data.get("@type") == "JobPosting":

                title = data.get("title")

                url = data.get("url")

                if title and url:

                    discovered_links.append(
                        JobLink(
                            title=title,
                            url=url,
                        )
                    )

            for value in data.values():

                self._extract_job_postings(
                    value,
                    discovered_links,
                )

        elif isinstance(data, list):

            for item in data:

                self._extract_job_postings(
                    item,
                    discovered_links,
                )
