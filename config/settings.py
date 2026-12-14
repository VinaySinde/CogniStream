
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


class Settings:
    PROJECT_NAME = os.getenv("PROJECT_NAME", "CogniStream")
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"

    CLICKHOUSE_HOST = os.getenv("CLICKHOUSE_HOST", "localhost")
    CLICKHOUSE_PORT = int(os.getenv("CLICKHOUSE_PORT", "8123"))
    CLICKHOUSE_USER = os.getenv("CLICKHOUSE_USER", "default")
    CLICKHOUSE_PASSWORD = os.getenv(
        "CLICKHOUSE_PASSWORD", "cognistream_dev"
    )
    CLICKHOUSE_DATABASE = os.getenv(
        "CLICKHOUSE_DATABASE", "cognistream"
    )

    API_HOST = os.getenv("API_HOST", "127.0.0.1")
    API_PORT = int(os.getenv("API_PORT", "8000"))

    RAW_DATA_PATH = BASE_DIR / os.getenv(
        "RAW_DATA_PATH", "data/raw"
    )
    PROCESSED_DATA_PATH = BASE_DIR / os.getenv(
        "PROCESSED_DATA_PATH", "data/processed"
    )
    CURATED_DATA_PATH = BASE_DIR / os.getenv(
        "CURATED_DATA_PATH", "data/curated"
    )

    FLOW_MINIMUM_MINUTES = int(
        os.getenv("FLOW_MINIMUM_MINUTES", "90")
    )
    SESSION_GAP_MINUTES = int(
        os.getenv("SESSION_GAP_MINUTES", "15")
    )
    CONTEXT_SWITCH_WINDOW_MINUTES = int(
        os.getenv("CONTEXT_SWITCH_WINDOW_MINUTES", "30")
    )

    APP_TIMEZONE = os.getenv("APP_TIMEZONE", "Asia/Kolkata")

    @staticmethod
    def load_yaml():
        config_path = BASE_DIR / "config" / "config.yaml"

        with open(config_path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)


settings = Settings()
