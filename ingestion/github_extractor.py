
import polars as pl
from config.settings import settings


def extract_github_events():
    path = settings.RAW_DATA_PATH / "github_events_raw.csv"

    if not path.exists():
        raise FileNotFoundError(f"GitHub dataset missing: {path}")

    df = pl.read_csv(path, infer_schema_length=10000)

    print(f"[GITHUB] Extracted {df.height} records")
    return df


if __name__ == "__main__":
    print(extract_github_events().head())
