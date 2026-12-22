
import polars as pl

from config.settings import settings
from data_engineering.event_standardizer import standardize_all

def transform_events():
    df = standardize_all()

    df = df.with_columns([
        pl.col("timestamp").dt.date().alias("event_date"),
        pl.col("timestamp").dt.hour().alias("event_hour"),
        pl.col("timestamp").dt.weekday().alias("day_of_week"),
    ])

    df = df.with_columns(
        pl.when(pl.col("event_hour").is_between(9, 17))
        .then(pl.lit("working_hours"))
        .otherwise(pl.lit("outside_working_hours"))
        .alias("work_period")
    )

    output = settings.CURATED_DATA_PATH / "unified_events.parquet"
    output.parent.mkdir(parents=True, exist_ok=True)

    df.write_parquet(output)

    print(f"[TRANSFORMATION] Saved {df.height} records")

    return df

if __name__ == "__main__":
    transform_events()