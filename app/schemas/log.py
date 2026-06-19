from pydantic import BaseModel
from datetime import datetime


class MonitorLogResponse(BaseModel):
    id: int
    service_id: int
    status: str
    status_code: int
    response_time_ms: int
    checked_at: datetime

    class Config:
        from_attributes = True