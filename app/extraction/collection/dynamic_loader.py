class DynamicJobLoader:
    """Attempts to reveal additional jobs on a listing page."""

    LOAD_MORE_TEXTS = [
        "load more",
        "show more",
        "view more",
        "see more jobs",
        "show more jobs",
        "load more jobs",
    ]

    NEXT_TEXTS = [
        "next",
        "next page",
        "older",
    ]

    def load_more(self, page) -> bool:
        """Click a visible Load More-style control when available."""

        for text in self.LOAD_MORE_TEXTS:

            locator = page.get_by_text(
                text,
                exact=True,
            )

            if self._try_click(
                page,
                locator,
            ):
                return True

        return False

    def go_to_next_page(self, page) -> bool:
        """Click a visible Next-style pagination control when available."""

        for text in self.NEXT_TEXTS:

            locator = page.get_by_text(
                text,
                exact=True,
            )

            if self._try_click(
                page,
                locator,
            ):
                return True

        next_rel = page.locator('a[rel="next"]')

        if self._try_click(
            page,
            next_rel,
        ):
            return True

        return False

    def scroll(self, page) -> bool:
        """Scroll to the bottom and return whether page height increased."""

        before_height = page.evaluate("document.body.scrollHeight")

        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

        page.wait_for_timeout(1500)

        after_height = page.evaluate("document.body.scrollHeight")

        return after_height > before_height

    def _try_click(
        self,
        page,
        locator,
    ) -> bool:
        """Safely click the first visible and enabled matching element."""

        try:

            count = locator.count()

            for index in range(count):

                element = locator.nth(index)

                if not element.is_visible():
                    continue

                if not element.is_enabled():
                    continue

                element.click(timeout=5000)

                page.wait_for_timeout(1500)

                return True

        except Exception:

            return False

        return False
