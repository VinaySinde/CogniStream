
from fastapi import APIRouter

from backend.database import read_curated, read_profiles

router = APIRouter(prefix="/api/overview", tags=["Overview"])


@router.get("/")
def get_overview():
    profiles = read_profiles()
    flow = read_curated("flow_analysis.parquet")
    context = read_curated("context_switching_analysis.parquet")
    interruption = read_curated("interruption_analysis.parquet")

    return {
        "total_developers": profiles.height,
        "total_focus_minutes": round(
            flow["total_focus_minutes"].sum(), 2
        ),
        "total_sessions": int(flow["total_sessions"].sum()),
        "long_focus_sessions": int(
            flow["long_focus_sessions"].sum()
        ),
        "total_context_switches": int(
            context["context_switches"].sum()
        ),
        "total_notifications": int(
            interruption["total_notifications"].sum()
        ),
        "automated_notifications": int(
            interruption["automated_notifications"].sum()
        ),
    }


@router.get("/productivity")
def get_productivity():
    df = read_curated("productivity_analysis.parquet")
    return df.to_dicts()
