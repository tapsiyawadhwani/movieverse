from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class WatchlistCreate(BaseModel):
    movie_id: UUID


class WatchlistResponse(BaseModel):
    id: UUID
    user_id: UUID
    movie_id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)