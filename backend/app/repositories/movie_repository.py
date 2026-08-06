from uuid import UUID

from sqlalchemy import asc, desc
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

    def get_all(
        self,
        search: str | None = None,
        language: str | None = None,
        country: str | None = None,
        featured: bool | None = None,
        sort: str | None = None,
        page: int = 1,
        size: int = 10,
    ) -> list[Movie]:
        query = self.db.query(Movie)

        if search:
            query = query.filter(
                Movie.title.ilike(f"%{search}%")
            )

        if language:
            query = query.filter(
                Movie.language == language
            )

        if country:
            query = query.filter(
                Movie.country == country
            )

        if featured is not None:
            query = query.filter(
                Movie.is_featured == featured
            )

        if sort == "rating":
            query = query.order_by(desc(Movie.rating))

        elif sort == "release_date":
            query = query.order_by(desc(Movie.release_date))

        else:
            query = query.order_by(asc(Movie.title))

        return (
            query.offset((page - 1) * size)
            .limit(size)
            .all()
        )

    def update(self, movie: Movie) -> Movie:
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def delete(self, movie: Movie) -> None:
        self.db.delete(movie)
        self.db.commit()