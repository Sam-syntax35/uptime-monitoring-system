from pydantic import BaseModel
from datetime import datetime


class HistoryResponse(BaseModel):
    status: str
    response_time_ms: int
    checked_at: datetime

    class Config:
        from_attributes = True