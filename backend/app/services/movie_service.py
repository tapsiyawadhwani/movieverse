from uuid import UUID

from app.models.movie import Movie
from app.repositories.genre_repository import GenreRepository
from app.repositories.movie_repository import MovieRepository
from app.repositories.person_repository import PersonRepository
from app.schemas.movie import MovieCreate, MovieUpdate


class MovieService:
    def __init__(
        self,
        repository: MovieRepository,
        genre_repository: GenreRepository,
        person_repository: PersonRepository,
    ):
        self.repository = repository
        self.genre_repository = genre_repository
        self.person_repository = person_repository

    def create_movie(self, request: MovieCreate) -> Movie:
        movie = Movie(
            title=request.title,
            description=request.description,
            release_date=request.release_date,
            duration=request.duration,
            language=request.language,
            country=request.country,
            poster_url=request.poster_url,
            trailer_url=request.trailer_url,
            is_featured=request.is_featured,
        )

        if request.genre_ids:
            movie.genres = [
                self.genre_repository.get_by_id(genre_id)
                for genre_id in request.genre_ids
            ]

        if request.person_ids:
            movie.people = [
                self.person_repository.get_by_id(person_id)
                for person_id in request.person_ids
            ]

        return self.repository.create(movie)

    def get_movie(self, movie_id: UUID) -> Movie:
        movie = self.repository.get_by_id(movie_id)

        if movie is None:
            raise ValueError("Movie not found")

        return movie

    def get_movies(
        self,
        search: str | None = None,
        language: str | None = None,
        country: str | None = None,
        featured: bool | None = None,
        sort: str | None = None,
        page: int = 1,
        size: int = 10,
    ) -> list[Movie]:
        return self.repository.get_all(
            search=search,
            language=language,
            country=country,
            featured=featured,
            sort=sort,
            page=page,
            size=size,
        )

    def update_movie(
        self,
        movie_id: UUID,
        request: MovieUpdate,
    ) -> Movie:
        movie = self.get_movie(movie_id)

        update_data = request.model_dump(exclude_unset=True)

        genre_ids = update_data.pop("genre_ids", None)
        person_ids = update_data.pop("person_ids", None)

        for key, value in update_data.items():
            setattr(movie, key, value)

        if genre_ids is not None:
            movie.genres = [
                self.genre_repository.get_by_id(genre_id)
                for genre_id in genre_ids
            ]

        if person_ids is not None:
            movie.people = [
                self.person_repository.get_by_id(person_id)
                for person_id in person_ids
            ]

        return self.repository.update(movie)

    def delete_movie(self, movie_id: UUID) -> None:
        movie = self.get_movie(movie_id)
        self.repository.delete(movie)