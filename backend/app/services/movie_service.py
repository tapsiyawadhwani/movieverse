from uuid import UUID

from app.models.movie import Movie
from app.repositories.movie_repository import MovieRepository
from app.schemas.movie import MovieCreate, MovieUpdate


class MovieService:
    def __init__(self, repository: MovieRepository):
        self.repository = repository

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

        return self.repository.create(movie)

    def get_movie(self, movie_id: UUID) -> Movie:
        movie = self.repository.get_by_id(movie_id)

        if not movie:
            raise ValueError("Movie not found")

        return movie

    def get_movies(self) -> list[Movie]:
        return self.repository.get_all()

    def update_movie(
        self,
        movie_id: UUID,
        request: MovieUpdate,
    ) -> Movie:
        movie = self.get_movie(movie_id)

        update_data = request.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(movie, key, value)

        return self.repository.update(movie)

    def delete_movie(self, movie_id: UUID) -> None:
        movie = self.get_movie(movie_id)
        self.repository.delete(movie)