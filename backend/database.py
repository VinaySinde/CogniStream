
import polars as pl

from config.settings import settings


def read_curated(filename):
    path = settings.CURATED_DATA_PATH / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Analytics file not found: {filename}. "
            "Run the analytics pipeline first."
        )

    return pl.read_parquet(path)


def read_profiles():
    path = settings.RAW_DATA_PATH / "developer_profiles_raw.csv"
    return pl.read_csv(path)


def to_records(df):
    return df.to_dicts()
