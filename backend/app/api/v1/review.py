from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.review import (
    ReviewCreate,
    ReviewResponse,
    ReviewUpdate,
)
from app.services.review_service import ReviewService

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"],
)


@router.post(
    "",
    response_model=ReviewResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_review(
    review_data: ReviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return  ReviewService.create_review(
        db=db,
        user_id=current_user.id,
        review_data=review_data,
    )


@router.get(
    "/movie/{movie_id}",
    response_model=list[ReviewResponse],
)
def get_movie_reviews(
    movie_id: UUID,
    db: Session = Depends(get_db),
):
    return  ReviewService.get_movie_reviews(
        db=db,
        movie_id=movie_id,
    )


@router.get(
    "/{review_id}",
    response_model=ReviewResponse,
)
def get_review(
    review_id: UUID,
    db: Session = Depends(get_db),
):
    return ReviewService.get_review(
        db=db,
        review_id=review_id,
    )


@router.put(
    "/{review_id}",
    response_model=ReviewResponse,
)
def update_review(
    review_id: UUID,
    review_data: ReviewUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ReviewService.update_review(
        db=db,
        review_id=review_id,
        user_id=current_user.id,
        review_data=review_data,
    )


@router.delete(
    "/{review_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_review(
    review_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ReviewService.delete_review(
        db=db,
        review_id=review_id,
        user_id=current_user.id,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)