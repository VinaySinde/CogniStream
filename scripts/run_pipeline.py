
from ingestion.ingestion_pipeline import ingest_dataset
from data_engineering.data_cleaner import clean_all_sources
from data_engineering.data_transformer import transform_events
from data_engineering.flow_state_processor import calculate_flow_sessions

from analytics.flow_state_analysis import analyze_flow_states
from analytics.context_switching_analysis import analyze_context_switching
from analytics.interruption_analysis import analyze_interruptions
from analytics.productivity_analysis import analyze_productivity
from analytics.team_performance_analysis import analyze_team_performance
from analytics.cognitive_load_analysis import analyze_cognitive_load


def run_pipeline():
    print("\n===== COGNISTREAM PIPELINE STARTED =====")

    ingest_dataset()
    clean_all_sources()
    transform_events()
    calculate_flow_sessions()

    analyze_flow_states()
    analyze_context_switching()
    analyze_interruptions()
    analyze_productivity()
    analyze_team_performance()
    analyze_cognitive_load()

    print("\n===== COGNISTREAM PIPELINE COMPLETED =====")


if __name__ == "__main__":
    run_pipeline()
