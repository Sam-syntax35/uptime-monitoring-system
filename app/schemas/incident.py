from pydantic import BaseModel
from datetime import datetime


class IncidentResponse(BaseModel):
    id: int
    service_id: int
    started_at: datetime
    ended_at: datetime | None
    is_resolved: bool
    duration_seconds: int | None

    class Config:
        from_attributes = True       
