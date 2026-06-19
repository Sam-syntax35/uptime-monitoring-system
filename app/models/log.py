from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column
)

from app.database import Base


class MonitorLog(Base):
    __tablename__ = "monitor_logs"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id")
    )

    status: Mapped[str] = mapped_column(
        String(10)
    )

    status_code: Mapped[int] = mapped_column(
        Integer
    )

    response_time_ms: Mapped[int] = mapped_column(
        Integer
    )

    checked_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )