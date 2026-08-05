from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.roles import require_admin
from app.repositories.genre_repository import GenreRepository
from app.schemas.genre import (
    GenreCreate,
    GenreResponse,
    GenreUpdate,
)
from app.services.genre_service import GenreService

router = APIRouter(
    prefix="/genres",
    tags=["Genres"],
)


def get_service(
    db: Session = Depends(get_db),
) -> GenreService:
    repository = GenreRepository(db)
    return GenreService(repository)


@router.post(
    "",
    response_model=GenreResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_genre(
    request: GenreCreate,
    service: GenreService = Depends(get_service),
    admin=Depends(require_admin),
):
    return service.create(request)


@router.get(
    "",
    response_model=list[GenreResponse],
)
def get_genres(
    service: GenreService = Depends(get_service),
):
    return service.get_all()


@router.get(
    "/{genre_id}",
    response_model=GenreResponse,
)
def get_genre(
    genre_id: UUID,
    service: GenreService = Depends(get_service),
):
    return service.get_by_id(genre_id)


@router.put(
    "/{genre_id}",
    response_model=GenreResponse,
)
def update_genre(
    genre_id: UUID,
    request: GenreUpdate,
    service: GenreService = Depends(get_service),
    admin=Depends(require_admin),
):
    return service.update(
        genre_id,
        request,
    )


@router.delete(
    "/{genre_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_genre(
    genre_id: UUID,
    service: GenreService = Depends(get_service),
    admin=Depends(require_admin),
):
    service.delete(genre_id)