from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.watchlist import Watchlist
from app.repositories.watchlist_repository import WatchlistRepository
from app.schemas.watchlist import WatchlistCreate


class WatchlistService:
    @staticmethod
    async def add_to_watchlist(
        db: Session,
        user_id: UUID,
        watchlist_data: WatchlistCreate,
    ) -> Watchlist:
        repository = WatchlistRepository(db)

        existing = repository.get_by_user_and_movie(
            user_id=user_id,
            movie_id=watchlist_data.movie_id,
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Movie already in watchlist",
            )

        watchlist = Watchlist(
            user_id=user_id,
            movie_id=watchlist_data.movie_id,
        )

        return repository.create(watchlist)

    @staticmethod
    async def get_watchlist(
        db: Session,
        user_id: UUID,
    ) -> list[Watchlist]:
        repository = WatchlistRepository(db)

        return repository.get_user_watchlist(user_id)

    @staticmethod
    async def remove_from_watchlist(
        db: Session,
        user_id: UUID,
        movie_id: UUID,
    ) -> None:
        repository = WatchlistRepository(db)

        watchlist = repository.get_by_user_and_movie(
            user_id=user_id,
            movie_id=movie_id,
        )

        if not watchlist:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Movie not found in watchlist",
            )

        repository.delete(watchlist)