class ElementRegistry:
    """Resolves agent element IDs to Playwright page locators."""

    AGENT_ATTRIBUTE = "data-agent-id"

    def resolve(self, page, element_id: str):
        """Return the Playwright locator registered for an agent element ID."""

        selector = f'[{self.AGENT_ATTRIBUTE}="{element_id}"]'

        locator = page.locator(selector)

        if locator.count() == 0:

            raise ValueError(f"Element ID not found: {element_id}")

        return locator.first
