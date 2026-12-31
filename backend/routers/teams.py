
from fastapi import APIRouter

from backend.database import read_curated

router = APIRouter(prefix="/api/teams", tags=["Team Analytics"])


@router.get("/")
def get_teams():
    return read_curated(
        "team_performance.parquet"
    ).to_dicts()


@router.get("/{team_name}")
def get_team(team_name: str):
    df = read_curated("team_performance.parquet")

    result = df.filter(
        df["team_name"] == team_name
    )

    return result.to_dicts()
