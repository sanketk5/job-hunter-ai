from fastapi import APIRouter

from app.agents.ats_detector.engine import ATSDetectionEngine

router = APIRouter()

engine = ATSDetectionEngine()


@router.get("/detect-ats")
def detect(url: str):

    return engine.detect(url)
