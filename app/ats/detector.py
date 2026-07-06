from urllib.parse import urlparse

from app.ats.detection_result import ATSDetectionResult
from app.ats.provider import ATSProvider


class ATSDetector:
    """Detects the ATS provider powering a company career page."""

    PROVIDER_DOMAINS = {
        ATSProvider.GREENHOUSE: [
            "greenhouse.io",
            "boards.greenhouse.io",
            "job-boards.greenhouse.io",
        ],
        ATSProvider.LEVER: [
            "lever.co",
            "jobs.lever.co",
        ],
        ATSProvider.ASHBY: [
            "ashbyhq.com",
            "jobs.ashbyhq.com",
        ],
        ATSProvider.WORKDAY: [
            "myworkdayjobs.com",
            "workday.com",
        ],
        ATSProvider.SMARTRECRUITERS: [
            "smartrecruiters.com",
            "jobs.smartrecruiters.com",
        ],
    }

    PROVIDER_TEXT_SIGNALS = {
        ATSProvider.GREENHOUSE: [
            "greenhouse",
        ],
        ATSProvider.LEVER: [
            "lever",
        ],
        ATSProvider.ASHBY: [
            "ashby",
        ],
        ATSProvider.WORKDAY: [
            "workday",
        ],
        ATSProvider.SMARTRECRUITERS: [
            "smartrecruiters",
        ],
    }

    def detect(
        self,
        page,
    ) -> ATSDetectionResult:
        """Detect the most probable ATS provider used by the page."""

        provider_scores = {
            provider: 0 for provider in ATSProvider if provider != ATSProvider.UNKNOWN
        }

        provider_signals = {provider: [] for provider in provider_scores}

        self._analyze_current_url(
            page=page,
            scores=provider_scores,
            signals=provider_signals,
        )

        self._analyze_links(
            page=page,
            scores=provider_scores,
            signals=provider_signals,
        )

        self._analyze_html(
            page=page,
            scores=provider_scores,
            signals=provider_signals,
        )

        best_provider = max(
            provider_scores,
            key=provider_scores.get,
        )

        best_score = provider_scores[best_provider]

        if best_score == 0:

            return ATSDetectionResult(
                provider=ATSProvider.UNKNOWN,
                confidence_score=0,
                signals=[],
            )

        return ATSDetectionResult(
            provider=best_provider,
            confidence_score=min(
                best_score,
                100,
            ),
            signals=provider_signals[best_provider],
        )

    def _analyze_current_url(
        self,
        page,
        scores,
        signals,
    ) -> None:
        """Analyze the current page URL for known ATS domains."""

        hostname = urlparse(page.url).netloc.lower()

        for provider, domains in self.PROVIDER_DOMAINS.items():

            if any(domain in hostname for domain in domains):

                scores[provider] += 60

                signals[provider].append(
                    f"Current page uses a known {provider.value} domain."
                )

    def _analyze_links(
        self,
        page,
        scores,
        signals,
    ) -> None:
        """Analyze page links for references to known ATS providers."""

        links = page.locator("a")

        count = links.count()

        detected_providers = set()

        for index in range(count):

            locator = links.nth(index)

            try:

                href = (locator.get_attribute("href") or "").lower()

                if not href:
                    continue

                hostname = urlparse(href).netloc.lower()

                for provider, domains in self.PROVIDER_DOMAINS.items():

                    if any(domain in hostname for domain in domains):

                        detected_providers.add(provider)

            except Exception:

                continue

        for provider in detected_providers:

            scores[provider] += 40

            signals[provider].append(f"Page contains links to {provider.value}.")

    def _analyze_html(
        self,
        page,
        scores,
        signals,
    ) -> None:
        """Analyze page HTML for known ATS technology signals."""

        html = page.content().lower()

        for provider, keywords in self.PROVIDER_TEXT_SIGNALS.items():

            if any(keyword in html for keyword in keywords):

                scores[provider] += 15

                signals[provider].append(
                    f"Page HTML contains {provider.value} signals."
                )
