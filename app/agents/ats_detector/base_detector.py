from abc import ABC, abstractmethod


class ATSDetector(ABC):

    @abstractmethod
    def detect(self, url: str, html: str):
        """
        Returns:
        {
            "matched": bool,
            "ats": str,
            "confidence": float,
            "job_board_url": str | None
        }
        """
        pass
