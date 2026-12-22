
from pathlib import Path

import clickhouse_connect
import polars as pl

from config.settings import settings
from database.clickhouse_connection import get_client


def load_events():
    path = settings.CURATED_DATA_PATH / "unified_events.parquet"

    if not path.exists():
        raise FileNotFoundError(
            "Run the transformation pipeline first."
        )

    df = pl.read_parquet(path)

    client = get_client()

    records = df.select([
        "event_id",
        "developer_id",
        "team_name",
        "event_type",
        "timestamp",
        "source",
    ]).to_dicts()

    values = [
        (
            row["event_id"],
            row["developer_id"],
            row["team_name"],
            row["event_type"],
            row["timestamp"],
            row["source"],
        )
        for row in records
    ]

    client.insert(
        "events",
        values,
        column_names=[
            "event_id",
            "developer_id",
            "team_name",
            "event_type",
            "timestamp",
            "source",
        ],
    )

    print(f"[CLICKHOUSE] Loaded {len(values)} events")


if __name__ == "__main__":
    load_events()
