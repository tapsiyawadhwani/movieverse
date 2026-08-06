import uuid
from datetime import date

from sqlalchemy import (
    Boolean,
    Column,
    Date,
    Float,
    ForeignKey,
    String,
    Table,
    Text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


movie_genres = Table(
    "movie_genres",
    Base.metadata,
    Column(
        "movie_id",
        UUID(as_uuid=True),
        ForeignKey("movies.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "genre_id",
        UUID(as_uuid=True),
        ForeignKey("genres.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


movie_people = Table(
    "movie_people",
    Base.metadata,
    Column(
        "movie_id",
        UUID(as_uuid=True),
        ForeignKey("movies.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "person_id",
        UUID(as_uuid=True),
        ForeignKey("people.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


class Movie(Base, TimestampMixin):
    __tablename__ = "movies"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    release_date: Mapped[date] = mapped_column(
        Date,
    )

    duration: Mapped[int] = mapped_column()

    language: Mapped[str] = mapped_column(
        String(50),
    )

    country: Mapped[str] = mapped_column(
        String(100),
    )

    poster_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    trailer_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    rating: Mapped[float] = mapped_column(
        Float,
        default=0.0,
    )

    is_featured: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    genres = relationship(
        "Genre",
        secondary=movie_genres,
        back_populates="movies",
    )

    people = relationship(
        "Person",
        secondary="movie_people",
        back_populates="movies",
    )

    reviews = relationship(
        "Review",
        back_populates="movie",
        cascade="all, delete-orphan",
    )