
from pathlib import Path

from config.settings import settings
from database.clickhouse_connection import get_client


def initialize_database():
    client = get_client()

    schema_dir = Path(__file__).resolve().parent.parent / (
        "database/schemas"
    )

    for schema_file in sorted(schema_dir.glob("*.sql")):
        sql = schema_file.read_text(encoding="utf-8")
        client.command(sql)

        print(f"[DATABASE] Created: {schema_file.name}")

    print("[DATABASE] Initialization completed")


if __name__ == "__main__":
    initialize_database()
