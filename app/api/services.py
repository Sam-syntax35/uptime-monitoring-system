from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy import select, func
from app.schemas.history import HistoryResponse


from app.database import get_db
from app.models.service import Service
from app.models.log import MonitorLog
from app.models.incident import Incident

from app.schemas.stats import ServiceStatsResponse

from app.schemas.service import (
    ServiceCreate,
    ServiceResponse
)

from app.schemas.log import (
    MonitorLogResponse
)

from app.schemas.incident import (
    IncidentResponse
)

router = APIRouter(
    prefix="/services",
    tags=["Services"]
)


@router.post("/", response_model=ServiceResponse)
async def create_service(
    service: ServiceCreate,
    db: AsyncSession = Depends(get_db)
):
    new_service = Service(
        name=service.name,
        url=str(service.url),
        interval_seconds=service.interval_seconds,
    )

    db.add(new_service)

    await db.commit()
    await db.refresh(new_service)

    return new_service


@router.get("/", response_model=list[ServiceResponse])
async def get_services(
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Service)
    )

    return result.scalars().all()


@router.get("/{service_id}", response_model=ServiceResponse)
async def get_service(
    service_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Service).where(
            Service.id == service_id
        )
    )

    service = result.scalar_one_or_none()

    if not service:
        raise HTTPException(
            status_code=404,
            detail="Service not found"
        )

    return service


@router.delete("/{service_id}")
async def delete_service(
    service_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Service).where(
            Service.id == service_id
        )
    )

    service = result.scalar_one_or_none()

    if not service:
        raise HTTPException(
            status_code=404,
            detail="Service not found"
        )

    await db.delete(service)
    await db.commit()

    return {
        "message": "Service deleted successfully"
    }


@router.get(
    "/{service_id}/logs",
    response_model=list[MonitorLogResponse]
)
async def get_service_logs(
    service_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(MonitorLog)
        .where(
            MonitorLog.service_id == service_id
        )
        .order_by(
            MonitorLog.checked_at.desc()
        )
        .limit(50)
    )

    return result.scalars().all()


@router.get(
    "/{service_id}/incidents",
    response_model=list[IncidentResponse]
)
async def get_service_incidents(
    service_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Incident)
        .where(
            Incident.service_id == service_id
        )
        .order_by(
            Incident.started_at.desc()
        )
    )

    return result.scalars().all()
@router.get(
    "/{service_id}/stats",
    response_model=ServiceStatsResponse
)
async def get_service_stats(
    service_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(MonitorLog).where(
            MonitorLog.service_id == service_id
        )
    )

    logs = result.scalars().all()

    total_checks = len(logs)

    successful_checks = len(
        [log for log in logs if log.status == "UP"]
    )

    failed_checks = len(
        [log for log in logs if log.status == "DOWN"]
    )

    uptime_percentage = (
        successful_checks / total_checks * 100
        if total_checks > 0
        else 0
    )

    response_times = [
        log.response_time_ms
        for log in logs
        if log.status == "UP"
    ]

    avg_response_time_ms = (
        sum(response_times) / len(response_times)
        if response_times
        else 0
    )

    return ServiceStatsResponse(
        service_id=service_id,
        uptime_percentage=round(
            uptime_percentage,
            2
        ),
        avg_response_time_ms=round(
            avg_response_time_ms,
            2
        ),
        total_checks=total_checks,
        successful_checks=successful_checks,
        failed_checks=failed_checks,
    )
@router.get(
    "/{service_id}/history",
    response_model=list[HistoryResponse]
)
async def get_service_history(
    service_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(MonitorLog)
        .where(
            MonitorLog.service_id == service_id
        )
        .order_by(
            MonitorLog.checked_at.desc()
        )
        .limit(100)
    )

    return result.scalars().all()