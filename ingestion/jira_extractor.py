
import polars as pl
from config.settings import settings


def extract_jira_events():
    path = settings.RAW_DATA_PATH / "jira_events_raw.csv"

    if not path.exists():
        raise FileNotFoundError(f"Jira dataset missing: {path}")

    df = pl.read_csv(path, infer_schema_length=10000)

    print(f"[JIRA] Extracted {df.height} records")
    return df


if __name__ == "__main__":
    print(extract_jira_events().head())
