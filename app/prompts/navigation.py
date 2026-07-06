import json
from dataclasses import asdict

from app.observation.interactive_element import InteractiveElement


class NavigationPromptBuilder:
    """Builds prompts for LLM-based browser navigation decisions."""

    def build(
        self,
        page_title: str,
        current_url: str,
        headings: list[str],
        elements: list[InteractiveElement],
        job_confidence: int,
    ) -> str:
        """Build a compact prompt for selecting the next navigation action."""

        element_data = [asdict(element) for element in elements]

        prompt_data = {
            "page_title": page_title,
            "current_url": current_url,
            "headings": headings,
            "job_detection_confidence": job_confidence,
            "available_elements": element_data,
        }

        return f"""
            You are an autonomous browser navigation agent.

            GOAL:
            Reach the page containing actual job listings.

            You must select the best next action based only on the provided page information.

            RULES:

            1. Prefer elements that directly lead to all job listings.
            2. Prefer links such as:
            - Explore Open Roles
            - Job Search
            - View Jobs
            - Open Positions
            3. Do not select:
            - Privacy
            - Cookie pages
            - Terms
            - News
            - Blog pages
            4. Do not invent element IDs.
            5. You may only select an element_id present in available_elements.
            6. Return only valid JSON.
            7. Do not return Markdown.
            8. Do not wrap the response in ```json blocks.

            AVAILABLE PAGE INFORMATION:

            {json.dumps(prompt_data, indent=2)}

            RESPONSE FORMAT:

            {{
                "action": "click",
                "element_id": "existing_element_id",
                "reason": "short explanation"
            }}
        """
