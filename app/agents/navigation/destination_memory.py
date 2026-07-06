class DestinationMemory:
    """Tracks destination URLs that previously failed navigation."""

    def __init__(self):
        """Initialize failed destination storage."""

        self.failed_destinations: set[str] = set()

    def mark_failed(
        self,
        url: str,
    ) -> None:
        """Record a destination URL as failed."""

        normalized_url = self._normalize_url(url)

        self.failed_destinations.add(normalized_url)

    def has_failed(
        self,
        url: str,
    ) -> bool:
        """Return whether a destination previously failed."""

        normalized_url = self._normalize_url(url)

        return normalized_url in self.failed_destinations

    def _normalize_url(
        self,
        url: str,
    ) -> str:
        """Normalize destination URL for consistent comparison."""

        return url.lower().strip().rstrip("/")
