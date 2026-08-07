from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.watchlist import Watchlist


class WatchlistRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, watchlist: Watchlist) -> Watchlist:
        self.db.add(watchlist)
        self.db.commit()
        self.db.refresh(watchlist)
        return watchlist

    def get_by_user_and_movie(
        self,
        user_id: UUID,
        movie_id: UUID,
    ) -> Watchlist | None:
        result = self.db.execute(
            select(Watchlist).where(
                Watchlist.user_id == user_id,
                Watchlist.movie_id == movie_id,
            )
        )
        return result.scalar_one_or_none()

    def get_user_watchlist(
        self,
        user_id: UUID,
    ) -> list[Watchlist]:
        result = self.db.execute(
            select(Watchlist).where(
                Watchlist.user_id == user_id
            )
        )
        return list(result.scalars().all())

    def delete(self, watchlist: Watchlist) -> None:
        self.db.delete(watchlist)
        self.db.commit()