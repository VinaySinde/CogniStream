
import polars as pl
from config.settings import settings


def extract_slack_events():
    path = settings.RAW_DATA_PATH / "slack_events_raw.csv"

    if not path.exists():
        raise FileNotFoundError(f"Slack dataset missing: {path}")

    df = pl.read_csv(path, infer_schema_length=10000)

    print(f"[SLACK] Extracted {df.height} records")
    return df


if __name__ == "__main__":
    print(extract_slack_events().head())
