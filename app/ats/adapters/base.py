from abc import ABC
from abc import abstractmethod

from app.extraction.job_link import JobLink


class BaseATSAdapter(ABC):
    """Defines the interface implemented by ATS-specific job adapters."""

    @abstractmethod
    def extract_jobs(
        self,
        page,
    ) -> list[JobLink]:
        """Extract jobs from the detected ATS platform."""

        pass