from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.review import Review


class ReviewRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, review: Review) -> Review:
        self.db.add(review)
        self.db.commit()
        self.db.refresh(review)
        return review

    def get_by_id(
        self,
        review_id: UUID,
    ) -> Review | None:
        result = self.db.execute(
            select(Review).where(
                Review.id == review_id
            )
        )
        return result.scalar_one_or_none()

    def get_by_user_and_movie(
        self,
        user_id: UUID,
        movie_id: UUID,
    ) -> Review | None:
        result = self.db.execute(
            select(Review).where(
                Review.user_id == user_id,
                Review.movie_id == movie_id,
            )
        )
        return result.scalar_one_or_none()

    def get_movie_reviews(
        self,
        movie_id: UUID,
    ) -> list[Review]:
        result = self.db.execute(
            select(Review).where(
                Review.movie_id == movie_id
            )
        )
        return list(result.scalars().all())

    def update(
        self,
        review: Review,
    ) -> Review:
        self.db.commit()
        self.db.refresh(review)
        return review

    def delete(
        self,
        review: Review,
    ) -> None:
        self.db.delete(review)
        self.db.commit()