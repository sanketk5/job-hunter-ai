from dataclasses import dataclass


@dataclass
class NavigationState:
    """Represents the observable state of a webpage during navigation."""

    url: str

    title: str

    element_identities: tuple[str, ...]

    def get_fingerprint(self) -> str:
        """Return a stable fingerprint representing the current page state."""

        normalized_url = self.url.lower().rstrip("/")

        normalized_title = " ".join(self.title.lower().split())

        sorted_elements = sorted(self.element_identities)

        return "|".join(
            [
                normalized_url,
                normalized_title,
                *sorted_elements,
            ]
        )
