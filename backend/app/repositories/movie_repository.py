from uuid import UUID

from sqlalchemy.orm import Session

from app.models.movie import Movie


class MovieRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, movie: Movie) -> Movie:
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def get_by_id(self, movie_id: UUID) -> Movie | None:
        return (
            self.db.query(Movie)
            .filter(Movie.id == movie_id)
            .first()
        )

    def get_all(self) -> list[Movie]:
        return self.db.query(Movie).all()

    def update(self, movie: Movie) -> Movie:
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def delete(self, movie: Movie) -> None:
        self.db.delete(movie)
        self.db.commit()