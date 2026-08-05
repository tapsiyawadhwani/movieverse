from datetime import date
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class PersonCreate(BaseModel):
    full_name: str
    biography: str | None = None
    birth_date: date | None = None
    profile_image: str | None = None


class PersonUpdate(BaseModel):
    full_name: str | None = None
    biography: str | None = None
    birth_date: date | None = None
    profile_image: str | None = None


class PersonResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    full_name: str
    biography: str | None
    birth_date: date | None
    profile_image: str | None