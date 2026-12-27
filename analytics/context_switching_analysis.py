
import polars as pl

from config.settings import settings


def analyze_context_switching():
    events_path = settings.PROCESSED_DATA_PATH / "unified_events.parquet"

    if not events_path.exists():
        raise FileNotFoundError(events_path)

    df = pl.read_parquet(events_path).sort(
        ["developer_id", "timestamp"]
    )

    df = df.with_columns(
        pl.col("timestamp")
        .diff()
        .over("developer_id")
        .dt.total_minutes()
        .alias("minutes_since_previous_event")
    )

    df = df.with_columns(
        (
            pl.col("source") !=
            pl.col("source").shift(1).over("developer_id")
        ).alias("source_switch")
    )

    summary = df.group_by("developer_id").agg([
        pl.col("source_switch").sum().alias("context_switches"),
        pl.col("minutes_since_previous_event")
        .mean()
        .alias("average_event_gap_minutes"),
        pl.len().alias("total_events"),
    ])

    summary = summary.with_columns(
        (
            pl.col("context_switches")
            / pl.col("total_events").clip(lower_bound=1)
            * 100
        ).round(2).alias("context_switch_rate")
    )

    output = settings.CURATED_DATA_PATH / (
        "context_switching_analysis.parquet"
    )

    summary.write_parquet(output)

    return summary


if __name__ == "__main__":
    print(analyze_context_switching())
