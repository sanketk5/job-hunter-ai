from app.agents.navigation.actions.base_action import BrowserAction


class ScrollAction(BrowserAction):
    """Executes vertical scrolling actions in the browser."""

    def execute(self, page, action):
        """Scroll downward and briefly wait for dynamic content to load."""

        page.mouse.wheel(
            0,
            3000,
        )

        page.wait_for_timeout(1000)
