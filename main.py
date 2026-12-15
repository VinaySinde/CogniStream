
import argparse

from config.logging_config import setup_logging
from config.settings import settings


def main():
    logger = setup_logging()

    parser = argparse.ArgumentParser(
        description="CogniStream Analytics Platform"
    )

    parser.add_argument(
        "--check",
        action="store_true",
        help="Check project configuration and directories"
    )

    parser.add_argument(
        "--generate-data",
        action="store_true",
        help="Generate synthetic raw developer activity data"
    )

    args = parser.parse_args()

    logger.info("Starting %s", settings.PROJECT_NAME)

    if args.check:
        directories = [
            settings.RAW_DATA_PATH,
            settings.PROCESSED_DATA_PATH,
            settings.CURATED_DATA_PATH,
        ]

        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            logger.info("Directory available: %s", directory)

        logger.info("Configuration check completed.")
        return

    if args.generate_data:
        from scripts.generate_raw_data import generate_all_data
        generate_all_data()
        logger.info("Raw data generation completed.")
        return

    print("\nCogniStream Developer Analytics Platform")
    print("----------------------------------------")
    print("1. Check configuration: python main.py --check")
    print("2. Generate raw data: python main.py --generate-data")


if __name__ == "__main__":
    main()
