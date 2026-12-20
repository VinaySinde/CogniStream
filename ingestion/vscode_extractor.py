
import polars as pl
from config.settings import settings


def extract_vscode_activity():
    path = settings.RAW_DATA_PATH / "vscode_activity_raw.csv"

    if not path.exists():
        raise FileNotFoundError(f"VS Code dataset missing: {path}")

    df = pl.read_csv(path, infer_schema_length=10000)

    print(f"[VSCODE] Extracted {df.height} records")
    return df


if __name__ == "__main__":
    print(extract_vscode_activity().head())
