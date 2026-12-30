
from fastapi import APIRouter

from backend.database import read_curated

router = APIRouter(prefix="/api/flow", tags=["Flow Analytics"])


@router.get("/sessions")
def get_flow_sessions():
    df = read_curated("flow_sessions.parquet")
    return df.to_dicts()


@router.get("/summary")
def get_flow_summary():
    df = read_curated("flow_analysis.parquet")
    return df.to_dicts()


@router.get("/long-focus")
def get_long_focus_sessions():
    df = read_curated("flow_sessions.parquet")

    df = df.filter(
        df["is_long_focus_session"] == True
    )

    return df.to_dicts()
