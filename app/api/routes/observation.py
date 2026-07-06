from dataclasses import asdict

from fastapi import APIRouter
from playwright.sync_api import sync_playwright

from app.observation.summarizer import DOMSummarizer

router = APIRouter()

summarizer = DOMSummarizer()


@router.get("/observe")
def observe(url: str):

    with sync_playwright() as playwright:

        browser = playwright.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(url, wait_until="networkidle")

        summary = summarizer.summarize(page)

        browser.close()

        return asdict(summary)
