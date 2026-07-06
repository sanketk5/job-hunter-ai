from app.agents.navigation.navigation_state import NavigationState


class NavigationMemory:
    """Tracks navigation history, actions, failures, and navigation cycles."""

    def __init__(self):
        """Initialize empty navigation memory."""

        self.visited_urls = set()

        self.state_visits = {}

        self.failed_actions = set()

        self.blocked_actions = set()

        self.navigation_path = []

        self.steps = []

    def create_state(
        self,
        page_summary,
    ) -> NavigationState:
        """Create a stable navigation state from the current page summary."""

        identities = tuple(element.get_identity() for element in page_summary.elements)

        return NavigationState(
            url=page_summary.url,
            title=page_summary.title,
            element_identities=identities,
        )

    def record_state(
        self,
        state: NavigationState,
    ) -> int:
        """Record a page state and return its total visit count."""

        fingerprint = state.get_fingerprint()

        new_count = (
            self.state_visits.get(
                fingerprint,
                0,
            )
            + 1
        )

        self.state_visits[fingerprint] = new_count

        self.visited_urls.add(self._normalize_url(state.url))

        self.navigation_path.append(fingerprint)

        return new_count

    def has_visited_url(
        self,
        url: str,
    ) -> bool:
        """Return whether the URL was previously visited."""

        return self._normalize_url(url) in self.visited_urls

    def has_visited_state(
        self,
        state: NavigationState,
    ) -> bool:
        """Return whether the exact page state was previously visited."""

        return state.get_fingerprint() in self.state_visits

    def is_loop(
        self,
        state: NavigationState,
    ) -> bool:
        """Return whether the page state was already visited."""

        return self.has_visited_state(state)

    def mark_action_failed(
        self,
        action_identity: str,
    ) -> None:
        """Mark an action as technically failed."""

        self.failed_actions.add(action_identity)

    def block_action(
        self,
        action_identity: str,
    ) -> None:
        """Block an action that caused unproductive navigation."""

        self.blocked_actions.add(action_identity)

    def get_excluded_actions(
        self,
    ) -> set[str]:
        """Return all actions that should not be selected again."""

        return self.failed_actions | self.blocked_actions

    def add_step(
        self,
        step: dict,
    ) -> None:
        """Store debugging information about a navigation step."""

        self.steps.append(step)

    def _normalize_url(
        self,
        url: str,
    ) -> str:
        """Normalize URLs for navigation history comparisons."""

        return url.lower().strip().rstrip("/")
