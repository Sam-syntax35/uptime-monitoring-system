from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.database import get_db
from app.models.service import Service
from app.models.log import MonitorLog
from app.models.incident import Incident

from app.schemas.dashboard import DashboardStats

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)
@router.get(
    "/stats",
    response_model=DashboardStats
)
async def get_dashboard_stats(
    db: AsyncSession = Depends(get_db)
):
    total_services = (
        await db.execute(
            select(func.count(Service.id))
        )
    ).scalar()

    total_checks = (
        await db.execute(
            select(func.count(MonitorLog.id))
        )
    ).scalar()

    active_incidents = (
        await db.execute(
            select(func.count(Incident.id))
            .where(
                Incident.is_resolved == False
            )
        )
    ).scalar()

    latest_logs = (
        await db.execute(
            select(MonitorLog)
            .order_by(
                MonitorLog.checked_at.desc()
            )
        )
    ).scalars().all()

    services_up = 0
    services_down = 0

    seen = set()

    for log in latest_logs:

        if log.service_id in seen:
            continue

        seen.add(log.service_id)

        if log.status == "UP":
            services_up += 1
        else:
            services_down += 1

    return DashboardStats(
        total_services=total_services,
        active_incidents=active_incidents,
        total_checks=total_checks,
        services_up=services_up,
        services_down=services_down,
    )