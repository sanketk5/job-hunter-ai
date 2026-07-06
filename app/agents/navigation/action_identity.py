from app.observation.page_summary import PageSummary


class ActionIdentityResolver:
    """Resolves temporary element IDs into stable element identities."""

    def resolve(
        self,
        page_summary: PageSummary,
        element_id: str,
    ) -> str:
        """Return the stable identity associated with an element ID."""

        for element in page_summary.elements:

            if element.id == element_id:

                return element.get_identity()

        raise ValueError(
            f"Unable to resolve element ID: {element_id}"
        )