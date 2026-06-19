from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.workers.pinger import run_monitoring

scheduler = AsyncIOScheduler()


def start_scheduler():
    print("SCHEDULER STARTED")

    scheduler.add_job(
        run_monitoring,
        "interval",
        seconds=60,
        id="monitoring_job",
        replace_existing=True,
    )

    scheduler.start()