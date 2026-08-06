from fastapi import FastAPI
import app.models
from app.api.v1 import (
    admin_router,
    auth_router,
    users_router,
    movies_router,
)
from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.core.logger import setup_logger
from app.middleware.logging import logging_middleware
from app.api.v1 import genres_router
from app.api.v1 import people_router
from app.api.v1 import reviews_router

setup_logger()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

register_exception_handlers(app)

app.middleware("http")(logging_middleware)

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

app.include_router(
    movies_router,
    prefix="/api/v1",
)

app.include_router(
    genres_router,
    prefix="/api/v1",
)
app.include_router(
    people_router,
    prefix="/api/v1",
)
app.include_router(
    reviews_router,
    prefix="/api/v1",
)

@app.get("/")
def root():
    return {
        "message": "MovieVerse API",
    }