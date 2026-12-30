
from fastapi import APIRouter, HTTPException

from backend.database import read_profiles, read_curated

router = APIRouter(prefix="/api/developers", tags=["Developers"])


@router.get("/")
def get_developers():
    profiles = read_profiles()
    return profiles.to_dicts()


@router.get("/{developer_id}")
def get_developer(developer_id: str):
    profiles = read_profiles()

    developer = profiles.filter(
        profiles["developer_id"] == developer_id
    )

    if developer.height == 0:
        raise HTTPException(
            status_code=404,
            detail="Developer not found"
        )

    return developer.to_dicts()[0]


@router.get("/{developer_id}/metrics")
def get_developer_metrics(developer_id: str):
    flow = read_curated("flow_analysis.parquet")
    context = read_curated("context_switching_analysis.parquet")
    productivity = read_curated("productivity_analysis.parquet")

    def find_record(df):
        filtered = df.filter(
            df["developer_id"] == developer_id
        )
        return filtered.to_dicts()[0] if filtered.height else None

    return {
        "developer_id": developer_id,
        "flow": find_record(flow),
        "context_switching": find_record(context),
        "productivity": find_record(productivity),
    }
