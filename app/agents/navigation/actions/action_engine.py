from app.agents.navigation.actions.click_action import ClickAction
from app.agents.navigation.actions.scroll_action import ScrollAction
from app.agents.navigation.actions.wait_action import WaitAction


class ActionEngine:
    """Routes navigation decisions to the correct browser action."""

    def __init__(self):
        """Initialize all supported browser actions."""

        self.actions = {
            "click": ClickAction(),
            "scroll": ScrollAction(),
            "wait": WaitAction(),
        }

    def execute(self, page, action):
        """Execute the browser action requested by a navigation decision."""

        action_name = action["action"]

        browser_action = self.actions.get(action_name)

        if browser_action is None:

            raise ValueError(f"Unsupported browser action: {action_name}")

        browser_action.execute(
            page,
            action,
        )

    def navigate_directly(
        self,
        page,
        url: str,
    ) -> None:
        """Navigate directly to a URL when normal browser clicking fails."""

        page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000,
        )
