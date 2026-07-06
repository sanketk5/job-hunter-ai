from app.agents.navigation.candidate_filter import CandidateElementFilter

from app.llm.response_parser import NavigationResponseParser
from app.llm.service import LLMService

from app.observation.page_summary import PageSummary

from app.prompts.navigation import NavigationPromptBuilder

from app.schemas.navigation import NavigationDecision


class NavigationDecisionAgent:
    """Uses an LLM to select the next browser navigation action."""

    def __init__(
        self,
        llm_service: LLMService,
    ):
        """Initialize navigation decision dependencies."""

        self.candidate_filter = CandidateElementFilter()

        self.prompt_builder = NavigationPromptBuilder()

        self.llm_service = llm_service

        self.response_parser = NavigationResponseParser()

    def decide(
        self,
        page_summary: PageSummary,
        excluded_element_identities: set[str] | None = None,
    ) -> NavigationDecision:
        """Choose and validate the next browser navigation action."""

        candidates = self.candidate_filter.filter(
            elements=page_summary.elements,
            excluded_identities=excluded_element_identities,
        )

        if not candidates:

            return NavigationDecision(
                action="stop",
                element_id=None,
                reason="No relevant navigation candidates found.",
            )

        prompt = self.prompt_builder.build(
            page_title=page_summary.title,
            current_url=page_summary.url,
            headings=page_summary.headings,
            elements=candidates,
            job_confidence=(page_summary.job_detection.confidence_score),
        )

        raw_response = self.llm_service.generate(prompt)

        decision = self.response_parser.parse(raw_response)

        self._validate_element_id(
            decision,
            candidates,
        )

        return decision

    def _validate_element_id(
        self,
        decision: NavigationDecision,
        candidates,
    ) -> None:
        """Verify that the LLM selected an existing candidate element."""

        if decision.action != "click":
            return

        valid_ids = {element.id for element in candidates}

        if decision.element_id not in valid_ids:

            raise ValueError(
                f"LLM selected invalid element ID: " f"{decision.element_id}"
            )
