from pydantic import BaseModel


class ServiceStatsResponse(BaseModel):
    service_id: int
    uptime_percentage: float
    avg_response_time_ms: float
    total_checks: int
    successful_checks: int
    failed_checks: int