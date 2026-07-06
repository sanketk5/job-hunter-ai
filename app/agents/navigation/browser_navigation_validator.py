class BrowserNavigationValidator:
    """Validates whether browser navigation reached a usable destination."""

    INVALID_URL_PREFIXES = (
        "chrome-error://",
        "about:blank",
        "data:",
    )

    def is_valid_destination(
        self,
        page,
    ) -> bool:
        """Return whether the current browser destination is usable."""

        current_url = page.url.lower().strip()

        if not current_url:
            return False

        if current_url.startswith(self.INVALID_URL_PREFIXES):
            return False

        return True
