
import polars as pl

from config.settings import settings


def analyze_interruptions():
    path = settings.PROCESSED_DATA_PATH / "slack_cleaned.parquet"

    if not path.exists():
        raise FileNotFoundError(path)

    df = pl.read_parquet(path)

    summary = df.group_by("developer_id").agg([
        pl.len().alias("total_notifications"),
        pl.col("is_automated").cast(pl.Int64)
        .sum().alias("automated_notifications"),
        pl.col("is_mention").cast(pl.Int64)
        .sum().alias("mention_count"),
        pl.col("event_type")
        .filter(pl.col("event_type") == "ci_cd_alert")
        .len()
        .alias("ci_cd_alerts"),
        pl.col("priority")
        .filter(pl.col("priority") == "high")
        .len()
        .alias("high_priority_events"),
    ])

    summary = summary.with_columns(
        (
            pl.col("automated_notifications")
            / pl.col("total_notifications").clip(lower_bound=1)
            * 100
        ).round(2).alias("automated_notification_percentage")
    )

    output = settings.CURATED_DATA_PATH / (
        "interruption_analysis.parquet"
    )

    summary.write_parquet(output)

    return summary


if __name__ == "__main__":
    print(analyze_interruptions())
