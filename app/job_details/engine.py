from app.extraction.job_link import JobLink

from app.job_details.extraction_result import (
    JobDetailExtractionResult,
)

from app.job_details.extractor import (
    JobDetailExtractor,
)

from app.job_details.model import JobDetail


class JobDetailEngine:
    """Coordinates browser navigation and raw job detail extraction."""

    def __init__(
        self,
        page_timeout: int = 30000,
    ):
        """Initialize job detail extraction dependencies."""

        self.page_timeout = page_timeout

        self.extractor = JobDetailExtractor()

    def extract(
        self,
        browser,
        job_link: JobLink,
    ) -> JobDetailExtractionResult:
        """Open a job page and extract its raw job information."""

        page = browser.new_page()

        try:

            page.goto(
                job_link.url,
                wait_until="domcontentloaded",
                timeout=self.page_timeout,
            )

            page.wait_for_timeout(1000)

            title = self.extractor.extract_title(
                page=page,
                fallback_title=job_link.title,
            )

            description = self.extractor.extract_description(page)

            if not description:

                return JobDetailExtractionResult(
                    success=False,
                    reason="Job page contained no extractable description.",
                )

            job = JobDetail(
                title=title,
                url=page.url,
                description=description,
            )

            return JobDetailExtractionResult(
                success=True,
                job=job,
                reason="Job details extracted successfully.",
            )

        except Exception as exc:

            return JobDetailExtractionResult(
                success=False,
                reason=f"Job detail extraction failed: {exc}",
            )

        finally:

            page.close()
