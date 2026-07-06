from app.ats.provider import ATSProvider


class ATSAdapterRegistry:
    """Stores and resolves adapters for supported ATS providers."""

    def __init__(self):
        """Initialize the ATS adapter registry."""

        self.adapters = {}

    def register(
        self,
        provider: ATSProvider,
        adapter,
    ) -> None:
        """Register an adapter for an ATS provider."""

        self.adapters[provider] = adapter

    def get(
        self,
        provider: ATSProvider,
    ):
        """Return the adapter registered for an ATS provider."""

        return self.adapters.get(provider)

    def has_adapter(
        self,
        provider: ATSProvider,
    ) -> bool:
        """Return whether an adapter exists for an ATS provider."""

        return provider in self.adapters
