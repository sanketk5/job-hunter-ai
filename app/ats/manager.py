from app.ats.adapter_registry import ATSAdapterRegistry
from app.ats.detector import ATSDetector
from app.ats.detection_result import ATSDetectionResult
from app.ats.extraction_result import ATSExtractionResult


class ATSManager:
    """Coordinates ATS detection and provider-specific adapter resolution."""

    def __init__(self):
        """Initialize ATS detection and adapter dependencies."""

        self.detector = ATSDetector()

        self.registry = ATSAdapterRegistry()

    def detect(
        self,
        page,
    ) -> ATSDetectionResult:
        """Detect the ATS provider used by the current page."""

        return self.detector.detect(page)

    def get_adapter(
        self,
        detection_result: ATSDetectionResult,
    ):
        """Return the adapter matching the detected ATS provider."""

        return self.registry.get(detection_result.provider)


    def extract_jobs(
        self,
        page,
        detection_result: ATSDetectionResult,
    ) -> ATSExtractionResult:
        """Extract jobs using the adapter for the detected ATS provider."""

        adapter = self.get_adapter(detection_result)

        if adapter is None:

            return ATSExtractionResult(
                success=False,
                provider=detection_result.provider,
                jobs=[],
                reason="No specialized ATS adapter is available.",
            )

        try:

            jobs = adapter.extract_jobs(page)

        except Exception as exc:

            return ATSExtractionResult(
                success=False,
                provider=detection_result.provider,
                jobs=[],
                reason=(f"ATS adapter extraction failed: {exc}"),
            )

        if not jobs:

            return ATSExtractionResult(
                success=False,
                provider=detection_result.provider,
                jobs=[],
                reason="ATS adapter returned no jobs.",
            )

        return ATSExtractionResult(
            success=True,
            provider=detection_result.provider,
            jobs=jobs,
            reason="Jobs extracted using specialized ATS adapter.",
        )
