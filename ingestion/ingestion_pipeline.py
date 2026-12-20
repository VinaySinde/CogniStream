
import json
from datetime import datetime, timezone

from config.settings import settings
from config.logging_config import setup_logging

from ingestion.github_extractor import extract_github_events
from ingestion.slack_extractor import extract_slack_events
from ingestion.jira_extractor import extract_jira_events
from ingestion.vscode_extractor import extract_vscode_activity


logger = setup_logging()


def save_processed_source(df, source_name):
    output_dir = settings.PROCESSED_DATA_PATH
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / f"{source_name}_extracted.parquet"

    df.write_parquet(output_file)

    logger.info(
        "%s: %s records saved to %s",
        source_name,
        df.height,
        output_file
    )

    return output_file


def ingest_dataset():
    logger.info("Starting CogniStream ingestion pipeline")

    extractors = {
        "github": extract_github_events,
        "slack": extract_slack_events,
        "jira": extract_jira_events,
        "vscode": extract_vscode_activity,
    }

    results = {}

    for source_name, extractor in extractors.items():
        try:
            df = extractor()
            output_file = save_processed_source(df, source_name)

            results[source_name] = {
                "status": "success",
                "records": df.height,
                "file": str(output_file),
            }

        except Exception as error:
            logger.exception(
                "Ingestion failed for %s", source_name
            )

            results[source_name] = {
                "status": "failed",
                "error": str(error),
            }

    report = {
        "pipeline": "CogniStream Ingestion",
        "execution_time": datetime.now(timezone.utc).isoformat(),
        "sources": results,
    }

    report_path = settings.PROCESSED_DATA_PATH / "ingestion_report.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    logger.info("Ingestion pipeline completed")

    return report


if __name__ == "__main__":
    print(json.dumps(ingest_dataset(), indent=4))
