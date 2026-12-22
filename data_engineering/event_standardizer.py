
import polars as pl
from config.settings import settings

def standardize_source(source):
    path = settings.PROCESSED_DATA_PATH / f"{source}_cleaned.parquet"

    if not path.exists():
        raise FileNotFoundError(path)

    df = pl.read_parquet(path)

    standard = df.select(
        [
            pl.col("event_id"),
            pl.col("developer_id"),
            pl.col("team_name"),
            pl.col("event_type"),
            pl.col("timestamp"),
            pl.col("source"),
        ]
    )

    return standard

def standardize_all():
    frames = [
        standardize_source(source)
        for source in ["github", "slack", "jira", "vscode"]
    ]

    combined = pl.concat(frames, how="vertical_relaxed")

    combined = combined.sort("timestamp")

    output = settings.PROCESSED_DATA_PATH / "unified_events.parquet"
    combined.write_parquet(output)

    print(f"[STANDARDIZATION] {combined.height} unified events")

    return combined

if __name__ == "__main__":
    standardize_all()