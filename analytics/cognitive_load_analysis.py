
import polars as pl

from config.settings import settings


def analyze_cognitive_load():
    context_path = settings.CURATED_DATA_PATH / (
        "context_switching_analysis.parquet"
    )

    interruption_path = settings.CURATED_DATA_PATH / (
        "interruption_analysis.parquet"
    )

    context = pl.read_parquet(context_path)
    interruption = pl.read_parquet(interruption_path)

    result = context.join(
        interruption,
        on="developer_id",
        how="full",
        coalesce=True
    )

    result = result.with_columns([
        pl.col("context_switch_rate").fill_null(0),
        pl.col("automated_notification_percentage").fill_null(0),
        pl.col("total_notifications").fill_null(0),
    ])

    result = result.with_columns(
        (
            pl.col("context_switch_rate").clip(0, 100) * 0.5
            + pl.col("automated_notification_percentage").clip(0, 100) * 0.3
            + (
                pl.col("total_notifications").clip(0, 100) / 100 * 20
            )
        ).round(2).alias("cognitive_load_index")
    )

    result = result.with_columns(
        pl.when(pl.col("cognitive_load_index") >= 70)
        .then(pl.lit("High"))
        .when(pl.col("cognitive_load_index") >= 40)
        .then(pl.lit("Moderate"))
        .otherwise(pl.lit("Low"))
        .alias("load_category")
    )

    output = settings.CURATED_DATA_PATH / (
        "cognitive_load_analysis.parquet"
    )

    result.write_parquet(output)

    return result


if __name__ == "__main__":
    print(analyze_cognitive_load())
