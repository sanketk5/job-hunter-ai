from dataclasses import dataclass

from urllib.parse import urlparse

from app.agents.navigation.browser_navigation_validator import (
    BrowserNavigationValidator,
)


@dataclass
class ExternalNavigationResult:
    """Stores the result of isolated external navigation."""

    success: bool

    page: object | None = None

    reason: str | None = None


class ExternalNavigationResolver:
    """Safely navigates external destinations using isolated browser pages."""

    def __init__(self):
        """Initialize external navigation dependencies."""

        self.browser_navigation_validator = BrowserNavigationValidator()

    def is_external(
        self,
        current_url: str,
        destination_url: str,
    ) -> bool:
        """Return whether destination belongs to a different domain."""

        current_domain = self._get_domain(current_url)

        destination_domain = self._get_domain(destination_url)

        return current_domain != destination_domain

    def resolve(
        self,
        browser,
        destination_url: str,
    ) -> ExternalNavigationResult:
        """Try loading an external destination in an isolated page."""

        isolated_page = browser.new_page()

        try:

            isolated_page.goto(
                destination_url,
                wait_until="domcontentloaded",
                timeout=30000,
            )

            isolated_page.wait_for_timeout(1000)

            is_valid = self.browser_navigation_validator.is_valid_destination(
                isolated_page
            )

            if not is_valid:

                isolated_page.close()

                return ExternalNavigationResult(
                    success=False,
                    reason=("External navigation reached " "an invalid destination."),
                )

            return ExternalNavigationResult(
                success=True,
                page=isolated_page,
                reason=("External destination loaded successfully."),
            )

        except Exception as exc:

            if not isolated_page.is_closed():

                isolated_page.close()

            return ExternalNavigationResult(
                success=False,
                reason=str(exc),
            )

    def _get_domain(
        self,
        url: str,
    ) -> str:
        """Extract normalized domain name from URL."""

        parsed_url = urlparse(url)

        return parsed_url.netloc.lower().removeprefix("www.")
