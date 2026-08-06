from datetime import date
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class MovieCreate(BaseModel):
    title: str
    description: str
    release_date: date
    duration: int
    language: str
    country: str
    poster_url: str | None = None
    trailer_url: str | None = None
    is_featured: bool = False

    genre_ids: list[UUID] = []
    person_ids: list[UUID] = []


class MovieUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    release_date: date | None = None
    duration: int | None = None
    language: str | None = None
    country: str | None = None
    poster_url: str | None = None
    trailer_url: str | None = None
    is_featured: bool | None = None

    genre_ids: list[UUID] | None = None
    person_ids: list[UUID] | None = None


class MovieResponse(BaseModel):
    id: UUID
    title: str
    description: str
    release_date: date
    duration: int
    language: str
    country: str
    poster_url: str | None
    trailer_url: str | None
    rating: float
    is_featured: bool

    model_config = ConfigDict(from_attributes=True)