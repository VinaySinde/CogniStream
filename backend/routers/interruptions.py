
from fastapi import APIRouter

from backend.database import read_curated

router = APIRouter(
    prefix="/api/interruptions",
    tags=["Interruption Analytics"]
)


@router.get("/")
def get_interruptions():
    return read_curated(
        "interruption_analysis.parquet"
    ).to_dicts()


@router.get("/context-switching")
def get_context_switching():
    return read_curated(
        "context_switching_analysis.parquet"
    ).to_dicts()


@router.get("/cognitive-load")
def get_cognitive_load():
    return read_curated(
        "cognitive_load_analysis.parquet"
    ).to_dicts()
