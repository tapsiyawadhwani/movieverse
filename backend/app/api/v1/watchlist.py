from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.watchlist import (
    WatchlistCreate,
    WatchlistResponse,
)
from app.services.watchlist_service import WatchlistService

router = APIRouter(prefix="/watchlist", tags=["Watchlist"])


@router.post(
    "",
    response_model=WatchlistResponse,
    status_code=status.HTTP_201_CREATED,
)
async def add_to_watchlist(
    watchlist_data: WatchlistCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await WatchlistService.add_to_watchlist(
        db=db,
        user_id=current_user.id,
        watchlist_data=watchlist_data,
    )


@router.get(
    "",
    response_model=list[WatchlistResponse],
)
async def get_watchlist(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await WatchlistService.get_watchlist(
        db=db,
        user_id=current_user.id,
    )


@router.delete(
    "/{movie_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def remove_from_watchlist(
    movie_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await WatchlistService.remove_from_watchlist(
        db=db,
        user_id=current_user.id,
        movie_id=movie_id,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)