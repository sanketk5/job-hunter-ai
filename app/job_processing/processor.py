from app.job_details.model import JobDetail

from app.job_processing.extraction_result import (
    JobProcessingResult,
)

from app.job_processing.model import StructuredJob

from app.job_processing.prompt_builder import (
    JobProcessingPromptBuilder,
)

from app.job_processing.response_parser import (
    JobProcessingResponseParser,
)


class JobProcessor:
    """Extracts normalized structured information from raw job details."""

    def __init__(
        self,
        llm_client,
    ):
        """Initialize structured job processing dependencies."""

        self.llm_client = llm_client

        self.prompt_builder = JobProcessingPromptBuilder()

        self.response_parser = JobProcessingResponseParser()

    def process(
        self,
        job: JobDetail,
    ) -> JobProcessingResult:
        """Convert raw job details into normalized structured job data."""

        prompt = self.prompt_builder.build(job)

        try:

            raw_response = self.llm_client.generate(prompt)

            extracted_data = self.response_parser.parse(raw_response)

        except Exception as exc:

            return JobProcessingResult(
                success=False,
                reason=(f"Structured job processing failed: {exc}"),
            )

        structured_job = StructuredJob(
            title=job.title,
            url=job.url,
            location=extracted_data["location"],
            remote_status=extracted_data["remote_status"],
            employment_type=extracted_data["employment_type"],
            experience=extracted_data["experience"],
            skills=extracted_data["skills"],
            description_summary=extracted_data["description_summary"],
        )

        return JobProcessingResult(
            success=True,
            job=structured_job,
            reason=("Job information structured successfully."),
        )
