from sqlalchemy.orm import Session

from app.models.genre import Genre


class GenreRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, genre: Genre) -> Genre:
        self.db.add(genre)
        self.db.commit()
        self.db.refresh(genre)
        return genre

    def get_by_name(self, name: str) -> Genre | None:
        return (
            self.db.query(Genre)
            .filter(Genre.name == name)
            .first()
        )

    def get_all(self) -> list[Genre]:
        return self.db.query(Genre).all()