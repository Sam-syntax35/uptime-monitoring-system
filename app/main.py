from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.workers.scheduler import start_scheduler

from app.api.router import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()
    yield


app = FastAPI(
    title="Uptime Monitoring API",
    lifespan=lifespan
)

app.include_router(api_router)


@app.get("/")
async def root():
    return {
        "message": "Uptime Monitoring API Running"
    }