from uuid import UUID

from app.core.exceptions import AppException
from app.models.genre import Genre
from app.repositories.genre_repository import GenreRepository
from app.schemas.genre import GenreCreate, GenreUpdate


class GenreService:
    def __init__(self, repository: GenreRepository):
        self.repository = repository

    def create(self, request: GenreCreate) -> Genre:
        if self.repository.get_by_name(request.name):
            raise AppException(
                "Genre already exists",
                400,
            )

        genre = Genre(
            name=request.name,
            description=request.description,
        )

        return self.repository.create(genre)

    def get_all(self) -> list[Genre]:
        return self.repository.get_all()

    def get_by_id(self, genre_id: UUID) -> Genre:
        genre = self.repository.get_by_id(genre_id)

        if genre is None:
            raise AppException(
                "Genre not found",
                404,
            )

        return genre

    def update(
        self,
        genre_id: UUID,
        request: GenreUpdate,
    ) -> Genre:
        genre = self.get_by_id(genre_id)

        if (
            request.name
            and request.name != genre.name
        ):
            existing = self.repository.get_by_name(
                request.name
            )

            if existing:
                raise AppException(
                    "Genre already exists",
                    400,
                )

            genre.name = request.name

        if request.description is not None:
            genre.description = request.description

        return self.repository.update(genre)

    def delete(self, genre_id: UUID) -> None:
        genre = self.get_by_id(genre_id)
        self.repository.delete(genre)