import uuid

from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.base import Base


class Book(Base):
    __tablename__ = "books"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    title: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    author: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    cover_url: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="TBR"
    )