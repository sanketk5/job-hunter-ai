from dataclasses import asdict
from app.llm.service import LLMService
from app.agents.navigation.engine import NavigationEngine

from app.ats.manager import ATSManager

from app.extraction.collection.collector import (
    JobListingCollector,
)

from app.job_details.collector import (
    JobDetailCollector,
)
from app.job_processing.pipeline import (
    JobProcessingPipeline,
)
from app.matching.prefilter import JobPreFilter
from app.matching.profile import CandidateProfile
from app.matching.pipeline import (
    JobMatchingPipeline,
)


class JobHunterAgent:
    """Coordinates job discovery and raw job detail extraction."""

    def __init__(
        self,
        max_navigation_steps: int = 10,
    ):
        """Initialize job hunting agent dependencies."""

        self.llm_service = LLMService()

        self.navigation_engine = NavigationEngine(
            llm_service=self.llm_service,
            max_steps=max_navigation_steps,
        )

        self.ats_manager = ATSManager()

        self.job_listing_collector = JobListingCollector(max_iterations=20)

        self.job_detail_collector = JobDetailCollector(maximum_jobs=20)

        self.job_processing_pipeline = JobProcessingPipeline(
            llm_client=self.llm_service
        )
        self.job_pre_filter = JobPreFilter()
        self.job_matching_pipeline = JobMatchingPipeline(minimum_score=60)

        self.candidate_profile = CandidateProfile(
            skills=[
                "Python",
                "Django",
                "FastAPI",
                "Flask",
            ],
            experience_years=4.5,
            preferred_locations=[
                "Mumbai",
            ],
            accepts_remote=True,
            target_keywords=[
                "python",
                "backend",
                "back-end",
                "software engineer",
                "software developer",
                "sde",
                "api engineer",
                "platform engineer",
            ],
            excluded_keywords=[
                "android",
                "ios",
                "frontend",
                "front-end",
                "quality",
                "qa",
                "sdet",
                "marketing",
                "sales",
                "legal",
                "finance",
                "accounting",
                "trainee",
                "intern",
                "internship",
            ],
        )

    def run(
        self,
        page,
        browser,
    ) -> dict:
        """Navigate, discover jobs, and extract raw job details."""

        navigation_result = self.navigation_engine.navigate(
            page=page,
            browser=browser,
        )

        if not navigation_result["success"]:

            return {
                "success": False,
                "navigation": navigation_result,
                "job_links": [],
                "job_details": [],
                "total_job_links": 0,
            }

        ats_detection = self.ats_manager.detect(page)

        ats_result = self.ats_manager.extract_jobs(
            page=page,
            detection_result=ats_detection,
        )

        if ats_result.success:

            job_links = ats_result.jobs

            extraction_method = "ats_adapter"

            extraction_reason = ats_result.reason

            collection_metadata = None

        else:

            collection_result = self.job_listing_collector.collect(page)

            job_links = collection_result.links

            extraction_method = "generic_collector"

            extraction_reason = ats_result.reason

            collection_metadata = {
                "iterations": (collection_result.iterations),
                "stop_reason": (collection_result.stop_reason),
            }

        pre_filter_result = self.job_pre_filter.filter(
            jobs=job_links,
            profile=self.candidate_profile,
        )

        relevant_job_links = pre_filter_result.accepted_jobs

        detail_result = self.job_detail_collector.collect(
            browser=browser,
            job_links=relevant_job_links,
        )

        processing_result = self.job_processing_pipeline.process(detail_result.jobs)
        matching_results = self.job_matching_pipeline.process(
            jobs=processing_result.jobs,
            profile=self.candidate_profile,
        )

        return {
            "success": True,
            "source": {
                "job_listing_url": (navigation_result["job_listing_url"]),
                "extraction_method": (extraction_method),
            },
            "jobs": [
                {
                    **asdict(result.job),
                    "match": {
                        "score": result.match_score,
                        "skill_score": (result.skill_score),
                        "experience_score": (result.experience_score),
                        "location_score": (result.location_score),
                        "matched_skills": (result.matched_skills),
                        "reasons": result.reasons,
                    },
                }
                for result in matching_results
            ],
            "summary": {
                "job_links_found": len(job_links),
                "jobs_after_prefilter": len(relevant_job_links),
                "jobs_rejected_by_prefilter": len(pre_filter_result.rejected_jobs),
                "details_extracted": (detail_result.total_successful),
                "jobs_processed": (processing_result.total_successful),
                "detail_failures": (detail_result.total_failed),
                "processing_failures": (processing_result.total_failed),
            },
        }

    def _serialize_ats_detection(
        self,
        ats_detection,
    ) -> dict:
        """Convert ATS detection information into JSON-safe data."""

        return {
            "provider": (ats_detection.provider.value),
            "confidence_score": (ats_detection.confidence_score),
            "signals": (ats_detection.signals),
        }

    def _serialize_job(
        self,
        job,
    ) -> dict:
        """Convert a job link into JSON-safe data."""

        data = asdict(job)

        data["sources"] = sorted(job.sources)

        return data
