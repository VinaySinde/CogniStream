
import polars as pl

from config.settings import settings


def analyze_team_performance():
    profile_path = settings.RAW_DATA_PATH / "developer_profiles_raw.csv"
    flow_path = settings.CURATED_DATA_PATH / "flow_analysis.parquet"
    context_path = settings.CURATED_DATA_PATH / (
        "context_switching_analysis.parquet"
    )

    profiles = pl.read_csv(profile_path)
    flow = pl.read_parquet(flow_path)
    context = pl.read_parquet(context_path)

    developer_metrics = (
        profiles.join(flow, on="developer_id", how="left")
        .join(context, on="developer_id", how="left")
    )

    team_summary = developer_metrics.group_by("team_name").agg([
        pl.col("developer_id").n_unique().alias("developer_count"),
        pl.col("total_sessions").sum().alias("total_sessions"),
        pl.col("total_focus_minutes").sum().alias("focus_minutes"),
        pl.col("flow_session_percentage")
        .mean().round(2).alias("average_flow_percentage"),
        pl.col("context_switches")
        .sum().alias("total_context_switches"),
    ])

    output = settings.CURATED_DATA_PATH / "team_performance.parquet"
    team_summary.write_parquet(output)

    return team_summary


if __name__ == "__main__":
    print(analyze_team_performance())
