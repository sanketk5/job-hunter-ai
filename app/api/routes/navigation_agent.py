from fastapi import APIRouter
from playwright.sync_api import sync_playwright

from app.agents.navigation.engine import NavigationEngine

from app.llm.service import LLMService

router = APIRouter()
llm_service = LLMService()
navigation_engine = NavigationEngine(llm_service=llm_service, max_steps=5)


@router.get("/navigate-to-jobs")
def navigate_to_jobs(url: str):
    """Navigate from a career page to its actual job listing page."""

    with sync_playwright() as playwright:

        browser = playwright.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000,
        )

        result = navigation_engine.navigate(page)

        browser.close()

        return result
