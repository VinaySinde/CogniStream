
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    application: str


class MetricResponse(BaseModel):
    total_developers: int
    total_focus_minutes: float
    total_context_switches: int
    average_flow_percentage: float


class DeveloperResponse(BaseModel):
    developer_id: str
    developer_name: str
    team_name: str
    role: str
