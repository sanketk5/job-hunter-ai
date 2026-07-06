from app.agents.navigation.navigation_state import NavigationState


class NavigationProgressDetector:
    """Determines whether a browser action caused meaningful page progress."""

    def has_progressed(
        self,
        before_state: NavigationState,
        after_state: NavigationState,
    ) -> bool:
        """Return whether the browser moved to a meaningfully different state."""

        return before_state.get_fingerprint() != after_state.get_fingerprint()
