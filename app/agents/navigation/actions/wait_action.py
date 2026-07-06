from app.agents.navigation.actions.base_action import BrowserAction


class WaitAction(BrowserAction):
    """Executes browser waiting actions."""

    def execute(self, page, action):
        """Wait for the requested number of seconds."""

        seconds = action.get(
            "seconds",
            2,
        )

        page.wait_for_timeout(seconds * 1000)
