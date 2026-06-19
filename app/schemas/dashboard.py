from pydantic import BaseModel


class DashboardStats(BaseModel):
    total_services: int
    active_incidents: int
    total_checks: int
    services_up: int
    services_down: int