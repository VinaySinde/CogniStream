
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator


def run_ingestion():
    from ingestion.ingestion_pipeline import ingest_dataset
    result = ingest_dataset()

    failed = [
        name for name, value in result["sources"].items()
        if value["status"] != "success"
    ]

    if failed:
        raise RuntimeError(f"Ingestion failures: {failed}")


def run_cleaning():
    from data_engineering.data_cleaner import clean_all_sources
    clean_all_sources()


def run_transformation():
    from data_engineering.data_transformer import transform_events
    transform_events()


def run_flow_processing():
    from data_engineering.flow_state_processor import calculate_flow_sessions
    calculate_flow_sessions()


def run_clickhouse_loading():
    from data_engineering.clickhouse_loader import load_events
    load_events()


default_args = {
    "owner": "cognistream",
    "depends_on_past": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="cognistream_developer_analytics",
    default_args=default_args,
    description="Developer flow analytics ETL pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["cognistream", "data-engineering"],
) as dag:

    ingestion = PythonOperator(
        task_id="ingest_developer_events",
        python_callable=run_ingestion,
    )

    cleaning = PythonOperator(
        task_id="clean_developer_events",
        python_callable=run_cleaning,
    )

    transformation = PythonOperator(
        task_id="transform_unified_events",
        python_callable=run_transformation,
    )

    flow_processing = PythonOperator(
        task_id="calculate_flow_sessions",
        python_callable=run_flow_processing,
    )

    loading = PythonOperator(
        task_id="load_clickhouse",
        python_callable=run_clickhouse_loading,
    )

    ingestion >> cleaning >> transformation >> flow_processing >> loading
