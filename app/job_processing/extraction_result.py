from dataclasses import dataclass
from typing import Optional

from app.job_processing.model import StructuredJob


@dataclass
class JobProcessingResult:
    """Stores the result of structured job information extraction."""

    success: bool

    job: Optional[StructuredJob] = None

    reason: str = ""
