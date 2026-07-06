from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from app.agents.navigation.actions.base_action import BrowserAction
from app.agents.navigation.element_registry import ElementRegistry


class ClickAction(BrowserAction):
    """Executes click actions on registered browser elements."""

    def __init__(self):
        """Initialize the click action dependencies."""

        self.registry = ElementRegistry()

    def execute(self, page, action):
        """Resolve the requested element and execute a browser click."""

        element_id = action["element_id"]

        locator = self.registry.resolve(
            page,
            element_id,
        )

        try:

            locator.click(timeout=5000)

            page.wait_for_load_state(
                "domcontentloaded",
                timeout=10000,
            )

        except PlaywrightTimeoutError:

            page.wait_for_timeout(2000)
