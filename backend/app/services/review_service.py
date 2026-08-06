from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.review import Review
from app.repositories.review_repository import ReviewRepository
from app.schemas.review import ReviewCreate, ReviewUpdate


class ReviewService:
    @staticmethod
    async def create_review(
        db: Session,
        user_id: UUID,
        review_data: ReviewCreate,
    ) -> Review:
        repository = ReviewRepository(db)

        existing_review = repository.get_user_review(
            user_id=user_id,
            movie_id=review_data.movie_id,
        )

        if existing_review:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="You have already reviewed this movie",
            )

        review = Review(
            user_id=user_id,
            movie_id=review_data.movie_id,
            rating=review_data.rating,
            comment=review_data.comment,
        )

        return repository.create(review)

    @staticmethod
    async def get_review(
        db: Session,
        review_id: UUID,
    ) -> Review:
        repository = ReviewRepository(db)

        review = repository.get_by_id(review_id)

        if not review:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Review not found",
            )

        return review

    @staticmethod
    async def get_movie_reviews(
        db: Session,
        movie_id: UUID,
    ) -> list[Review]:
        repository = ReviewRepository(db)

        return repository.get_movie_reviews(movie_id)

    @staticmethod
    async def update_review(
        db: Session,
        review_id: UUID,
        user_id: UUID,
        review_data: ReviewUpdate,
    ) -> Review:
        repository = ReviewRepository(db)

        review = repository.get_by_id(review_id)

        if not review:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Review not found",
            )

        if review.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this review",
            )

        if review_data.rating is not None:
            review.rating = review_data.rating

        if review_data.comment is not None:
            review.comment = review_data.comment

        return repository.update(review)

    @staticmethod
    async def delete_review(
        db: Session,
        review_id: UUID,
        user_id: UUID,
    ) -> None:
        repository = ReviewRepository(db)

        review = repository.get_by_id(review_id)

        if not review:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Review not found",
            )

        if review.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this review",
            )

        repository.delete(review)