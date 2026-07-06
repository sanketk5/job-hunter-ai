class JobDetailExtractor:
    """Extracts raw job information from an individual job page."""

    CONTENT_SELECTORS = [
        "main",
        "article",
        '[role="main"]',
        ".job-description",
        ".job-details",
        ".job-detail",
        "#job-description",
        "#job-details",
    ]

    def extract_title(
        self,
        page,
        fallback_title: str,
    ) -> str:
        """Extract the job title or return the supplied fallback title."""

        heading = page.locator("h1").first

        try:

            if heading.count() > 0:

                title = heading.inner_text().strip()

                if title:

                    return title

        except Exception:

            pass

        return fallback_title

    def extract_description(
        self,
        page,
    ) -> str:
        """Extract the most relevant raw text from the job page."""

        candidates = []

        for selector in self.CONTENT_SELECTORS:

            locator = page.locator(selector)

            count = locator.count()

            for index in range(count):

                element = locator.nth(index)

                try:

                    if not element.is_visible():
                        continue

                    text = element.inner_text().strip()

                    if not text:

                        continue

                    candidates.append(text)

                except Exception:

                    continue

        if candidates:

            return max(
                candidates,
                key=len,
            )

        return self._extract_body_text(page)

    def _extract_body_text(
        self,
        page,
    ) -> str:
        """Extract body text as the final content fallback."""

        try:

            body = page.locator("body")

            return body.inner_text().strip()

        except Exception:

            return ""
