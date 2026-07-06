from app.agents.navigation.actions.action_engine import ActionEngine

from app.agents.navigation.action_identity import (
    ActionIdentityResolver,
)

from app.agents.navigation.browser_navigation_validator import (
    BrowserNavigationValidator,
)

from app.agents.navigation.decision_agent import (
    NavigationDecisionAgent,
)

from app.agents.navigation.memory import NavigationMemory

from app.agents.navigation.progress_detector import (
    NavigationProgressDetector,
)

from app.extraction.listing_probe import JobListingProbe

from app.llm.service import LLMService

from app.observation.summarizer import DOMSummarizer
from app.agents.navigation.destination_memory import (
    DestinationMemory,
)

from app.agents.navigation.external_navigation_resolver import (
    ExternalNavigationResolver,
)


class NavigationEngine:
    """Autonomously navigates career pages with failure and loop detection."""

    def __init__(
        self,
        llm_service: LLMService,
        max_steps: int = 5,
    ):
        """Initialize navigation dependencies and navigation limits."""

        self.max_steps = max_steps

        self.summarizer = DOMSummarizer()

        self.decision_agent = NavigationDecisionAgent(llm_service=llm_service)

        self.action_engine = ActionEngine()

        self.progress_detector = NavigationProgressDetector()

        self.action_identity_resolver = ActionIdentityResolver()

        self.browser_navigation_validator = BrowserNavigationValidator()

        self.job_listing_probe = JobListingProbe(minimum_jobs=2)
        self.external_navigation_resolver = ExternalNavigationResolver()

    def navigate(
        self,
        page,
        browser,
    ) -> dict:
        """Navigate until job listings are found or navigation cannot continue."""

        memory = NavigationMemory()

        destination_memory = DestinationMemory()

        for step_number in range(
            1,
            self.max_steps + 1,
        ):

            summary = self.summarizer.summarize(page)

            current_state = memory.create_state(summary)

            if not memory.has_visited_state(current_state):

                memory.record_state(current_state)

            self._print_navigation_status(
                step_number=step_number,
                page=page,
                summary=summary,
            )

            detection_result = self._detect_job_listing(
                page=page,
                summary=summary,
                memory=memory,
            )

            if detection_result:

                return detection_result

            decision = self.decision_agent.decide(
                page_summary=summary,
                excluded_element_identities=(memory.get_excluded_actions()),
            )

            if decision.action == "stop":

                return self._build_stop_result(
                    step_number=step_number,
                    page=page,
                    decision=decision,
                    memory=memory,
                )

            action_identity = self._resolve_action_identity(
                summary=summary,
                decision=decision,
            )
            destination_url = self._get_destination_url(
                summary=summary,
                decision=decision,
            )
            if destination_url and destination_memory.has_failed(destination_url):

                if action_identity:

                    memory.block_action(action_identity)

                memory.add_step(
                    {
                        "step": step_number,
                        "url": summary.url,
                        "action": decision.action,
                        "element_id": decision.element_id,
                        "action_identity": action_identity,
                        "status": "destination_skipped",
                        "reason": ("Destination URL previously failed."),
                    }
                )

                continue

            action_successful = self._execute_action(
                page=page,
                summary=summary,
                decision=decision,
                action_identity=action_identity,
                step_number=step_number,
                memory=memory,
            )

            if not action_successful:

                recovery_successful = self._recover_page(
                    page=page,
                    fallback_url=summary.url,
                )

                if not recovery_successful:

                    return {
                        "success": False,
                        "job_listing_url": None,
                        "steps": memory.steps,
                        "reason": (
                            "Browser navigation failed and "
                            "page recovery was unsuccessful."
                        ),
                    }

                continue

            new_summary = self.summarizer.summarize(page)

            new_state = memory.create_state(new_summary)

            caused_cycle = memory.has_visited_state(new_state)

            if caused_cycle:

                self._handle_cycle(
                    page=page,
                    summary=summary,
                    new_summary=new_summary,
                    decision=decision,
                    action_identity=action_identity,
                    step_number=step_number,
                    memory=memory,
                )

                recovery_successful = self._recover_page(
                    page=page,
                    fallback_url=summary.url,
                )

                if not recovery_successful:

                    return {
                        "success": False,
                        "job_listing_url": None,
                        "steps": memory.steps,
                        "reason": (
                            "Navigation cycle detected and "
                            "page recovery was unsuccessful."
                        ),
                    }

                continue

            has_progressed = self.progress_detector.has_progressed(
                before_state=current_state,
                after_state=new_state,
            )

            self._record_progress(
                step_number=step_number,
                summary=summary,
                new_summary=new_summary,
                decision=decision,
                action_identity=action_identity,
                has_progressed=has_progressed,
                memory=memory,
            )

        return {
            "success": False,
            "job_listing_url": None,
            "steps": memory.steps,
            "reason": (f"Maximum navigation steps " f"({self.max_steps}) reached."),
        }

    def _detect_job_listing(
        self,
        page,
        summary,
        memory: NavigationMemory,
    ) -> dict | None:
        """Detect job listings using page signals and extraction evidence."""

        if summary.job_detection.is_job_listing:

            return {
                "success": True,
                "job_listing_url": page.url,
                "job_detection": {
                    "confidence_score": (summary.job_detection.confidence_score),
                    "signals": (summary.job_detection.signals),
                },
                "steps": memory.steps,
                "reason": "Job listing page detected.",
            }

        listing_probe_result = self.job_listing_probe.probe(page)

        if not listing_probe_result.is_probable_listing:

            return None

        return {
            "success": True,
            "job_listing_url": page.url,
            "job_detection": {
                "confidence_score": (listing_probe_result.confidence_score),
                "signals": (listing_probe_result.signals),
            },
            "steps": memory.steps,
            "reason": (
                "Job listing page detected using " "validated job link extraction."
            ),
        }

    def _resolve_action_identity(
        self,
        summary,
        decision,
    ) -> str | None:
        """Resolve a stable identity for a navigation action."""

        if decision.action != "click":

            return None

        return self.action_identity_resolver.resolve(
            page_summary=summary,
            element_id=decision.element_id,
        )

    def _execute_action(
        self,
        page,
        summary,
        decision,
        action_identity: str | None,
        step_number: int,
        memory: NavigationMemory,
    ) -> bool:
        """Execute and validate a browser navigation action."""

        try:

            self.action_engine.execute(
                page,
                decision.model_dump(),
            )

            page.wait_for_timeout(1000)

            is_valid_destination = (
                self.browser_navigation_validator.is_valid_destination(page)
            )

            if not is_valid_destination:

                raise RuntimeError(
                    "Browser navigation reached " f"an invalid destination: {page.url}"
                )

            return True

        except Exception as exc:

            if action_identity:

                memory.mark_action_failed(action_identity)

                memory.block_action(action_identity)

            memory.add_step(
                {
                    "step": step_number,
                    "url_before": summary.url,
                    "url_after": page.url,
                    "action": decision.action,
                    "element_id": decision.element_id,
                    "action_identity": action_identity,
                    "status": "navigation_failed",
                    "reason": str(exc),
                }
            )

            return False

    def _handle_cycle(
        self,
        page,
        summary,
        new_summary,
        decision,
        action_identity: str | None,
        step_number: int,
        memory: NavigationMemory,
    ) -> None:
        """Record and block a navigation action that caused a cycle."""

        if action_identity:

            memory.block_action(action_identity)

        memory.add_step(
            {
                "step": step_number,
                "url_before": summary.url,
                "url_after": new_summary.url,
                "action": decision.action,
                "element_id": decision.element_id,
                "action_identity": action_identity,
                "status": "cycle_detected",
                "reason": ("Action returned to a " "previously visited page state."),
            }
        )

    def _record_progress(
        self,
        step_number: int,
        summary,
        new_summary,
        decision,
        action_identity: str | None,
        has_progressed: bool,
        memory: NavigationMemory,
    ) -> None:
        """Record the result of a successful navigation action."""

        if not has_progressed and action_identity:

            memory.mark_action_failed(action_identity)

            memory.block_action(action_identity)

        memory.add_step(
            {
                "step": step_number,
                "url_before": summary.url,
                "url_after": new_summary.url,
                "action": decision.action,
                "element_id": decision.element_id,
                "action_identity": action_identity,
                "status": ("progressed" if has_progressed else "no_progress"),
                "reason": decision.reason,
            }
        )

    def _recover_page(
        self,
        page,
        fallback_url: str,
    ) -> bool:
        """Safely recover the browser to the last known valid page."""

        try:

            page.wait_for_timeout(1000)

            page.goto(
                fallback_url,
                wait_until="commit",
                timeout=30000,
            )

            page.wait_for_timeout(1000)

            return self.browser_navigation_validator.is_valid_destination(page)

        except Exception as exc:

            print(f"PAGE RECOVERY FAILED: {exc}")

            return False

    def _build_stop_result(
        self,
        step_number: int,
        page,
        decision,
        memory: NavigationMemory,
    ) -> dict:
        """Build navigation result when the decision agent stops."""

        memory.add_step(
            {
                "step": step_number,
                "url": page.url,
                "action": "stop",
                "element_id": None,
                "reason": decision.reason,
            }
        )

        return {
            "success": False,
            "job_listing_url": None,
            "steps": memory.steps,
            "reason": decision.reason,
        }

    def _print_navigation_status(
        self,
        step_number: int,
        page,
        summary,
    ) -> None:
        """Print navigation diagnostics for development and debugging."""

        print(f"""
NAVIGATION STEP: {step_number}
CURRENT URL: {page.url}
PAGE TITLE: {summary.title}
JOB LISTING: {summary.job_detection.is_job_listing}
CONFIDENCE: {summary.job_detection.confidence_score}
SIGNALS: {summary.job_detection.signals}
""")

    def _get_destination_url(
        self,
        summary,
        decision,
    ) -> str | None:
        """Return the destination URL selected by a navigation decision."""

        if decision.action != "click":

            return None

        for element in summary.elements:

            if element.id == decision.element_id:

                return element.href

        return None
