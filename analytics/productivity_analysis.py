
import polars as pl

from config.settings import settings


def analyze_productivity():
    github_path = settings.PROCESSED_DATA_PATH / "github_cleaned.parquet"
    vscode_path = settings.PROCESSED_DATA_PATH / "vscode_cleaned.parquet"

    github = pl.read_parquet(github_path)
    vscode = pl.read_parquet(vscode_path)

    commits = (
        github.group_by("developer_id")
        .agg([
            pl.col("event_type")
            .filter(pl.col("event_type") == "commit")
            .len()
            .alias("commit_count"),

            pl.col("event_type")
            .filter(pl.col("event_type") == "pull_request")
            .len()
            .alias("pull_request_count"),

            pl.col("lines_added").sum().alias("total_lines_added"),
        ])
    )

    coding = (
        vscode.group_by("developer_id")
        .agg([
            pl.col("activity_duration_seconds")
            .filter(pl.col("event_type") != "idle")
            .sum()
            .alias("active_ide_seconds"),

            pl.col("idle_duration_seconds")
            .sum()
            .alias("idle_seconds"),
        ])
    )

    result = commits.join(
        coding,
        on="developer_id",
        how="full",
        coalesce=True
    )

    result = result.with_columns([
        pl.col("active_ide_seconds").fill_null(0),
        pl.col("idle_seconds").fill_null(0),
        pl.col("commit_count").fill_null(0),
        pl.col("pull_request_count").fill_null(0),
        pl.col("total_lines_added").fill_null(0),
    ])

    result = result.with_columns(
        (
            pl.col("active_ide_seconds") / 3600
        ).round(2).alias("active_ide_hours")
    )

    output = settings.CURATED_DATA_PATH / "productivity_analysis.parquet"
    result.write_parquet(output)

    return result


if __name__ == "__main__":
    print(analyze_productivity())
