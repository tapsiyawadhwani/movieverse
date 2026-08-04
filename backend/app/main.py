from fastapi import FastAPI

from app.api.v1 import auth_router, users_router
from app.core.config import settings
from app.api.v1 import (
    admin_router,
    auth_router,
    users_router,
)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

app.include_router(
    auth_router,
    prefix="/api/v1",
)

app.include_router(
    users_router,
    prefix="/api/v1",
)

app.include_router(
    admin_router,
    prefix="/api/v1",
)

@app.get("/")
def root():
    return {"message": "MovieVerse API"}

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }