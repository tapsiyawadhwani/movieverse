from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import AppException
from app.dependencies.auth import (
    get_admin_user,
    get_current_user,
)
from app.models.user import User
from app.repositories.genre_repository import GenreRepository
from app.repositories.movie_repository import MovieRepository
from app.repositories.person_repository import PersonRepository
from app.schemas.movie import (
    MovieCreate,
    MovieResponse,
    MovieUpdate,
)
from app.services.movie_service import MovieService

router = APIRouter(
    prefix="/movies",
    tags=["Movies"],
)


def get_movie_service(db: Session) -> MovieService:
    return MovieService(
        MovieRepository(db),
        GenreRepository(db),
        PersonRepository(db),
    )


@router.post(
    "",
    response_model=MovieResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_movie(
    request: MovieCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    service = get_movie_service(db)

    try:
        return service.create_movie(request)
    except ValueError as exc:
        raise AppException(
            str(exc),
            status.HTTP_400_BAD_REQUEST,
        )


@router.get(
    "",
    response_model=list[MovieResponse],
)
def get_movies(
    search: str | None = None,
    language: str | None = None,
    country: str | None = None,
    featured: bool | None = None,
    sort: str | None = None,
    page: int = 1,
    size: int = 10,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    service = get_movie_service(db)

    return service.get_movies(
        search=search,
        language=language,
        country=country,
        featured=featured,
        sort=sort,
        page=page,
        size=size,
    )

@router.get(
    "/{movie_id}",
    response_model=MovieResponse,
)
def get_movie(
    movie_id: UUID,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    service = get_movie_service(db)

    try:
        return service.get_movie(movie_id)
    except ValueError as exc:
        raise AppException(
            str(exc),
            status.HTTP_404_NOT_FOUND,
        )


@router.put(
    "/{movie_id}",
    response_model=MovieResponse,
)
def update_movie(
    movie_id: UUID,
    request: MovieUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    service = get_movie_service(db)

    try:
        return service.update_movie(movie_id, request)
    except ValueError as exc:
        raise AppException(
            str(exc),
            status.HTTP_404_NOT_FOUND,
        )


@router.delete(
    "/{movie_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_movie(
    movie_id: UUID,
    db: Session = Depends(get_db),
    _: User = Depends(get_admin_user),
):
    service = get_movie_service(db)

    try:
        service.delete_movie(movie_id)
    except ValueError as exc:
        raise AppException(
            str(exc),
            status.HTTP_404_NOT_FOUND,
        )