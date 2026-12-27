
import polars as pl

from config.settings import settings


def analyze_flow_states():
    path = settings.CURATED_DATA_PATH / "flow_sessions.parquet"

    if not path.exists():
        raise FileNotFoundError(
            "Flow sessions not found. Run flow_state_processor first."
        )

    df = pl.read_parquet(path)

    summary = df.group_by("developer_id").agg([
        pl.len().alias("total_sessions"),
        pl.col("duration_minutes").sum().alias("total_focus_minutes"),
        pl.col("duration_minutes").mean().alias("average_session_minutes"),
        pl.col("is_long_focus_session").sum().alias(
            "long_focus_sessions"
        ),
        pl.col("slack_event_count").sum().alias(
            "slack_events_during_sessions"
        ),
    ])

    summary = summary.with_columns(
        (
            pl.col("long_focus_sessions")
            / pl.col("total_sessions").clip(lower_bound=1)
            * 100
        ).round(2).alias("flow_session_percentage")
    )

    output = settings.CURATED_DATA_PATH / "flow_analysis.parquet"
    summary.write_parquet(output)

    return summary


if __name__ == "__main__":
    print(analyze_flow_states())
