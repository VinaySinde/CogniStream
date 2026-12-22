
import polars as pl
from config.settings import settings

def clean_dataframe(df, source_name):
    original_count = df.height

    # Remove duplicate event identifiers.
    if "event_id" in df.columns:
        df = df.unique(
            subset=["event_id"],
            keep="first",
            maintain_order=True
        )

    # Remove records without essential identifiers.
    if "developer_id" in df.columns:
        df = df.filter(
            pl.col("developer_id").is_not_null()
            & (pl.col("developer_id").str.strip_chars() != "")
        )

    # Parse timestamps and remove invalid records.
    if "timestamp" in df.columns:
        df = df.with_columns(
            pl.col("timestamp")
            .str.to_datetime(
                time_zone="UTC",
                strict=False,
                exact=True
            )
            .alias("timestamp")
        )

        df = df.filter(pl.col("timestamp").is_not_null())

    # Standardize string fields.
    for column in ["event_type", "source", "team_name"]:
        if column in df.columns:
            df = df.with_columns(
                pl.col(column).cast(pl.String).str.to_lowercase()
            )

    cleaned_count = df.height

    print(
        f"[CLEANING] {source_name}: "
        f"{original_count} -> {cleaned_count}"
    )

    return df

def clean_all_sources():
    sources = [
        "github", "slack", "jira", "vscode"
    ]

    for source in sources:
        path = settings.PROCESSED_DATA_PATH / (
            f"{source}_extracted.parquet"
        )

        if not path.exists():
            raise FileNotFoundError(path)

        df = pl.read_parquet(path)
        cleaned = clean_dataframe(df, source)

        output = settings.PROCESSED_DATA_PATH / (
            f"{source}_cleaned.parquet"
        )

        cleaned.write_parquet(output)

if __name__ == "__main__":
    clean_all_sources()