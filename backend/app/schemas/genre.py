from uuid import UUID

from pydantic import BaseModel, ConfigDict


class GenreCreate(BaseModel):
    name: str
    description: str | None = None


class GenreUpdate(BaseModel):
    name: str | None = None
    description: str | None = None


class GenreResponse(BaseModel):
    id: UUID
    name: str
    description: str | None

    model_config = ConfigDict(
        from_attributes=True,
    )