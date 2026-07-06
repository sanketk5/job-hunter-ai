from app.observation.interactive_element import InteractiveElement


class CandidateElementFilter:
    """Filters interactive elements to find likely job-navigation candidates."""

    PRIORITY_KEYWORDS = [
        "open roles",
        "explore open roles",
        "view roles",
        "open positions",
        "view positions",
        "job search",
        "search jobs",
        "view jobs",
        "browse jobs",
        "jobs",
        "careers",
        "opportunities",
        "join us",
        "join our team",
        "engineering",
    ]

    EXCLUDED_KEYWORDS = [
        "privacy",
        "cookie",
        "terms",
        "sitemap",
        "news",
        "faq",
        "language",
    ]

    def filter(
        self,
        elements: list[InteractiveElement],
        excluded_identities: set[str] | None = None,
        limit: int = 20,
    ) -> list[InteractiveElement]:
        """Return relevant elements whose stable identities are not excluded."""

        excluded_identities = excluded_identities or set()

        scored_elements = []

        for element in elements:

            identity = element.get_identity()

            if identity in excluded_identities:
                continue

            score = self._calculate_score(element)

            if score > 0:

                scored_elements.append((score, element))

        scored_elements.sort(
            key=lambda item: item[0],
            reverse=True,
        )

        return [element for _, element in scored_elements[:limit]]

    def _calculate_score(
        self,
        element: InteractiveElement,
    ) -> int:
        """Calculate a navigation relevance score for an element."""

        text = element.text.lower().strip()
        href = (element.href or "").lower()

        if any(keyword in text for keyword in self.EXCLUDED_KEYWORDS):
            return 0

        score = 0

        for index, keyword in enumerate(self.PRIORITY_KEYWORDS):

            if keyword in text:

                score += len(self.PRIORITY_KEYWORDS) - index

        if "/jobs" in href:
            score += 10

        if "/positions" in href:
            score += 10

        if "/careers" in href:
            score += 8

        return score
