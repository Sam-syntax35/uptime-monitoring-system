from datetime import datetime

import httpx

from sqlalchemy import select

from app.database import AsyncSessionLocal
from app.models.service import Service
from app.models.log import MonitorLog
from app.models.incident import Incident


async def handle_incident(service: Service, status: str):
    async with AsyncSessionLocal() as db:

        # Last 3 logs
        result = await db.execute(
            select(MonitorLog)
            .where(MonitorLog.service_id == service.id)
            .order_by(MonitorLog.id.desc())
            .limit(3)
        )

        logs = result.scalars().all()

        # Active incident
        result = await db.execute(
            select(Incident)
            .where(
                Incident.service_id == service.id,
                Incident.is_resolved == False
            )
        )

        active_incident = result.scalar_one_or_none()

        # Create Incident
        if (
            len(logs) == 3
            and all(log.status == "DOWN" for log in logs)
            and active_incident is None
        ):
            incident = Incident(
                service_id=service.id
            )

            db.add(incident)
            await db.commit()

            print(
                f"INCIDENT CREATED FOR {service.name}"
            )

        # Resolve Incident
        elif (
            status == "UP"
            and active_incident
        ):
            active_incident.is_resolved = True
            active_incident.ended_at = datetime.utcnow()

            active_incident.duration_seconds = int(
                (
                    active_incident.ended_at
                    - active_incident.started_at
                ).total_seconds()
            )

            await db.commit()

            print(
                f"INCIDENT RESOLVED FOR {service.name}"
            )


async def check_service(service: Service):
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(service.url)

            status = (
                "UP"
                if response.status_code < 400
                else "DOWN"
            )

            async with AsyncSessionLocal() as db:
                log = MonitorLog(
                    service_id=service.id,
                    status=status,
                    status_code=response.status_code,
                    response_time_ms=(
                        int(
                            response.elapsed.total_seconds()
                            * 1000
                        )
                        if response.elapsed
                        else 0
                    ),
                )

                db.add(log)
                await db.commit()

            await handle_incident(
                service,
                status
            )

    except Exception as e:
        print(
            f"Error checking {service.url}: {e}"
        )

        async with AsyncSessionLocal() as db:
            log = MonitorLog(
                service_id=service.id,
                status="DOWN",
                status_code=0,
                response_time_ms=0,
            )

            db.add(log)
            await db.commit()

        await handle_incident(
            service,
            "DOWN"
        )


async def run_monitoring():
    print("MONITORING JOB RUNNING")

    async with AsyncSessionLocal() as db:
        result = await db.execute(
            select(Service)
        )

        services = result.scalars().all()

        print(
            f"Found {len(services)} services"
        )

        for service in services:
            print(
                f"Checking: {service.url}"
            )

            await check_service(service)