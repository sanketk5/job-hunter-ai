from dataclasses import dataclass
from typing import Optional

from app.job_details.model import JobDetail


@dataclass
class JobDetailExtractionResult:
    """Stores the result of an individual job detail extraction attempt."""

    success: bool

    job: Optional[JobDetail] = None

    reason: str = ""
