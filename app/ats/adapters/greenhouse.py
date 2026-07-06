from urllib.parse import urljoin

from app.ats.adapters.base import BaseATSAdapter
from app.extraction.job_link import JobLink


class GreenhouseAdapter(BaseATSAdapter):
    """Extracts job links from Greenhouse-powered job boards."""

    JOB_LINK_SELECTORS = [
        'a[href*="/jobs/"]',
        'a[href*="gh_jid="]',
    ]

    def extract_jobs(
        self,
        page,
    ) -> list[JobLink]:
        """Extract and return jobs from a Greenhouse job board."""

        discovered_jobs = []

        for selector in self.JOB_LINK_SELECTORS:

            jobs = self._extract_from_selector(
                page=page,
                selector=selector,
            )

            discovered_jobs.extend(jobs)

        return self._deduplicate(discovered_jobs)

    def _extract_from_selector(
        self,
        page,
        selector: str,
    ) -> list[JobLink]:
        """Extract job links matching a Greenhouse selector."""

        discovered_jobs = []

        links = page.locator(selector)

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

                discovered_jobs.append(
                    JobLink(
                        title=title,
                        url=absolute_url,
                        sources={self.__class__.__name__},
                    )
                )

            except Exception:

                continue

        return discovered_jobs

    def _deduplicate(
        self,
        jobs: list[JobLink],
    ) -> list[JobLink]:
        """Remove duplicate Greenhouse jobs using normalized URLs."""

        unique_jobs = {}

        for job in jobs:

            normalized_url = job.url.strip().rstrip("/")

            if normalized_url not in unique_jobs:

                unique_jobs[normalized_url] = job

        return list(unique_jobs.values())
