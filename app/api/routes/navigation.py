from dataclasses import asdict

from fastapi import APIRouter

from playwright.sync_api import sync_playwright
from app.llm.service import LLMService
from app.agents.navigation.decision_agent import NavigationDecisionAgent

from app.observation.summarizer import DOMSummarizer

router = APIRouter()

summarizer = DOMSummarizer()

llm_service = LLMService()

navigation_agent = NavigationDecisionAgent(llm_service=llm_service)


@router.get("/navigation-decision")
def navigation_decision(url: str):
    """Observe a webpage and return the LLM's next navigation decision."""

    with sync_playwright() as playwright:

        browser = playwright.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(
            url,
            wait_until="networkidle",
        )

        summary = summarizer.summarize(page)

        decision = navigation_agent.decide(summary)

        browser.close()

        return {
            "page_summary": asdict(summary),
            "decision": decision.model_dump(),
        }
