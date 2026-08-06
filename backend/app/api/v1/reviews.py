from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.auth import get_current_user
from app.core.database import get_db
from app.models.user import User
from app.schemas.review import ReviewCreate, ReviewResponse, ReviewUpdate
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
async def create_review(
    review: ReviewCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await ReviewService.create_review(
        db=db,
        user_id=current_user.id,
        review_data=review,
    )


@router.get(
    "/{review_id}",
    response_model=ReviewResponse,
)
async def get_review(
    review_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ReviewService.get_review(
        db=db,
        review_id=review_id,
    )


@router.get(
    "/movie/{movie_id}",
    response_model=list[ReviewResponse],
)
async def get_movie_reviews(
    movie_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    return await ReviewService.get_movie_reviews(
        db=db,
        movie_id=movie_id,
    )


@router.put(
    "/{review_id}",
    response_model=ReviewResponse,
)
async def update_review(
    review_id: UUID,
    review: ReviewUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await ReviewService.update_review(
        db=db,
        review_id=review_id,
        user_id=current_user.id,
        review_data=review,
    )


@router.delete(
    "/{review_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_review(
    review_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await ReviewService.delete_review(
        db=db,
        review_id=review_id,
        user_id=current_user.id,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)