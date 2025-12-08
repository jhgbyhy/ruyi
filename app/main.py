from fastapi import FastAPI

from core.config import settings
from app.routes import router as agent_router

app = FastAPI(
    title=settings.project_name,
    description=settings.project_name,
    version=settings.version,
)

app.include_router(agent_router, tags=["Agent"])
