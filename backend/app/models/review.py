from uuid import UUID, uuid4

from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy import CheckConstraint, ForeignKey, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Review(Base, TimestampMixin):
    __tablename__ = "reviews"

    __table_args__ = (
        CheckConstraint(
            "rating >= 1 AND rating <= 5",
            name="check_rating_range",
        ),
    )

    id: Mapped[UUID] = mapped_column(
    Uuid,
    primary_key=True,
    default=uuid4,
    )

    user_id: Mapped[UUID] = mapped_column(
    Uuid,
    ForeignKey("users.id", ondelete="CASCADE"),
    nullable=False,
    )

    movie_id: Mapped[UUID] = mapped_column(
    Uuid,
    ForeignKey("movies.id", ondelete="CASCADE"),
    nullable=False,
    )

    rating: Mapped[int] = mapped_column(
        nullable=False,
    )

    comment: Mapped[str | None] = mapped_column(
        nullable=True,
    )

    user = relationship(
        "User",
        back_populates="reviews",
    )

    movie = relationship(
        "Movie",
        back_populates="reviews",
    )