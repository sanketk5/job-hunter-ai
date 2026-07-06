from abc import ABC
from abc import abstractmethod

from app.extraction.job_link import JobLink


class JobLinkExtractionStrategy(ABC):
    """Defines the interface implemented by job link extraction strategies."""

    @abstractmethod
    def extract(self, page) -> list[JobLink]:
        """Extract probable job links from the supplied browser page."""

        pass
