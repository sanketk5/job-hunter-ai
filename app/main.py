from fastapi import FastAPI

from app.core.config import settings
from app.core.logger import logger
from app.api.routes.company import router as company_router
from app.api.routes.discovery import router as discovery_router
from app.api.routes.ats import router as ats_router
from app.api.routes.llm import router as llm_router
from app.api.routes.observation import router as observation_router
from app.api.routes.navigation import router as navigation_router
from app.api.routes.navigation_agent import router as navigation_agent_router
from app.api.routes.job_hunter import router as job_hunter_router

app = FastAPI(title=settings.APP_NAME)
app.include_router(llm_router)
app.include_router(ats_router)
app.include_router(observation_router)
app.include_router(navigation_router)
app.include_router(navigation_agent_router)
app.include_router(company_router)
app.include_router(job_hunter_router)
app.include_router(discovery_router)


@app.get("/")
def home():

    logger.info("Home API called")

    return {"message": "Job Hunter AI Running"}
