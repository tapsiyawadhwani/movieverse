from uuid import UUID

from pydantic import BaseModel, ConfigDict


class GenreCreate(BaseModel):
    name: str


class GenreResponse(BaseModel):
    id: UUID
    name: str

    model_config = ConfigDict(from_attributes=True)