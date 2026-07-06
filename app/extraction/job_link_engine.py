from app.extraction.job_link import JobLink
from app.extraction.job_link_result import JobLinkResult

from app.extraction.strategies.dom_pattern import DOMPatternStrategy

from app.extraction.strategies.structured_data import (
    StructuredDataStrategy,
)

from app.extraction.strategies.url_pattern import URLPatternStrategy
from app.extraction.validation.validator import JobLinkValidator


class JobLinkEngine:
    """Coordinates multiple job link extraction strategies."""

    def __init__(self):
        """Initialize all supported job link extraction strategies."""

        self.strategies = [
            StructuredDataStrategy(),
            URLPatternStrategy(),
            DOMPatternStrategy(),
        ]
        self.validator = JobLinkValidator()

    def extract(
        self,
        page,
    ) -> JobLinkResult:
        """Extract, deduplicate, validate, and return probable job links."""

        discovered_links = []

        for strategy in self.strategies:

            try:

                links = strategy.extract(page)

                strategy_name = strategy.__class__.__name__

                for link in links:

                    link.sources.add(strategy_name)

                print(f"{strategy_name} " f"found {len(links)} job links.")

                discovered_links.extend(links)

            except Exception as exc:

                print(
                    f"Job extraction strategy failed: "
                    f"{strategy.__class__.__name__}: {exc}"
                )

        unique_links = self._deduplicate(discovered_links)

        valid_links = []

        rejected_links = []

        for link in unique_links:

            validation_result = self.validator.validate(link)

            link.confidence_score = validation_result.confidence_score

            link.validation_signals = validation_result.signals

            if validation_result.is_valid:

                valid_links.append(link)

            else:

                rejected_links.append(link)

        return JobLinkResult(
            links=valid_links,
            rejected_links=rejected_links,
            total_found=len(valid_links),
            total_rejected=len(rejected_links),
        )

    def _deduplicate(
        self,
        links: list[JobLink],
    ) -> list[JobLink]:
        """Merge duplicate job links and preserve extraction evidence."""

        unique_links = {}

        for link in links:

            normalized_url = self._normalize_url(link.url)

            if normalized_url not in unique_links:

                unique_links[normalized_url] = JobLink(
                    title=link.title,
                    url=normalized_url,
                    sources=set(link.sources),
                )

                continue

            existing_link = unique_links[normalized_url]

            existing_link.sources.update(link.sources)

            if len(link.title) > len(existing_link.title):

                existing_link.title = link.title

        return list(unique_links.values())

    def _normalize_url(
        self,
        url: str,
    ) -> str:
        """Normalize a job URL for reliable deduplication."""

        return url.strip().rstrip("/")
