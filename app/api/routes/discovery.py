from fastapi import APIRouter

from app.agents.career_discovery.engine import CareerDiscoveryEngine
engine = CareerDiscoveryEngine()
router = APIRouter()


@router.get("/discover-careers")
def discover(url: str):

    return {"careers_url": engine.discover(url)}
