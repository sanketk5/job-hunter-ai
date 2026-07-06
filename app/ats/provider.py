from enum import Enum


class ATSProvider(str, Enum):
    """Defines supported Applicant Tracking System providers."""

    GREENHOUSE = "greenhouse"

    LEVER = "lever"

    ASHBY = "ashby"

    WORKDAY = "workday"

    SMARTRECRUITERS = "smartrecruiters"

    UNKNOWN = "unknown"
