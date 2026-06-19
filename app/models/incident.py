from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    DateTime,
    Boolean,
    Integer
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column
)

from app.database import Base


class Incident(Base):
    __tablename__ = "incidents"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id")
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    is_resolved: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    duration_seconds: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )