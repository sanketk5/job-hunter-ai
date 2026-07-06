from app.observation.interactive_element import InteractiveElement


class InteractiveElementDetector:
    """Detects visible interactive elements and registers them in the DOM."""

    AGENT_ATTRIBUTE = "data-agent-id"

    def detect(self, page) -> list[InteractiveElement]:
        """Find visible interactive elements and assign stable agent IDs."""

        elements = []

        locators = page.locator("a, button")

        count = locators.count()

        element_counter = 0

        for index in range(count):

            locator = locators.nth(index)

            try:

                if not locator.is_visible():
                    continue

                text = locator.inner_text().strip()

                if not text:
                    continue

                element_id = f"el_{element_counter}"

                locator.evaluate(
                    """
                    (element, agentId) => {
                        element.setAttribute(
                            "data-agent-id",
                            agentId
                        );
                    }
                    """,
                    element_id,
                )

                element = InteractiveElement(
                    id=element_id,
                    text=text,
                    tag=locator.evaluate("element => element.tagName.toLowerCase()"),
                    href=locator.get_attribute("href"),
                    role=locator.get_attribute("role"),
                )

                elements.append(element)

                element_counter += 1

            except Exception:

                continue

        return elements
