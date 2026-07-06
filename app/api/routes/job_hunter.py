from fastapi import APIRouter

from playwright.sync_api import sync_playwright

from app.agents.job_hunter import JobHunterAgent

router = APIRouter()

job_hunter = JobHunterAgent(max_navigation_steps=10)


@router.get("/hunt-jobs")
def hunt_jobs(
    url: str,
):
    """Navigate to job listings and extract individual job URLs."""

    with sync_playwright() as playwright:

        browser = playwright.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000,
        )

        # result = job_hunter.run(page)
        result = job_hunter.run(
            page=page,
            browser=browser,
        )

        browser.close()

        return result
