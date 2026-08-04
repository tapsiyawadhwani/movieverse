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
from app.repositories.movie_repository import MovieRepository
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
    service = MovieService(MovieRepository(db))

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
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    service = MovieService(MovieRepository(db))
    return service.get_movies()


@router.get(
    "/{movie_id}",
    response_model=MovieResponse,
)
def get_movie(
    movie_id: UUID,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    service = MovieService(MovieRepository(db))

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
    service = MovieService(MovieRepository(db))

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
    service = MovieService(MovieRepository(db))

    try:
        service.delete_movie(movie_id)
    except ValueError as exc:
        raise AppException(
            str(exc),
            status.HTTP_404_NOT_FOUND,
        )