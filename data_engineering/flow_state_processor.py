
import polars as pl

from config.settings import settings


def calculate_flow_sessions():
    vscode_path = (
        settings.PROCESSED_DATA_PATH / "vscode_cleaned.parquet"
    )

    slack_path = (
        settings.PROCESSED_DATA_PATH / "slack_cleaned.parquet"
    )

    vscode = pl.read_parquet(vscode_path)
    slack = pl.read_parquet(slack_path)

    vscode = vscode.filter(
        pl.col("event_type").is_in([
            "coding",
            "file_open",
            "file_save",
            "debugging",
            "terminal_command",
        ])
    ).sort(["developer_id", "timestamp"])

    sessions = []

    gap_minutes = settings.SESSION_GAP_MINUTES

    for developer_id in vscode["developer_id"].unique().to_list():
        developer_events = vscode.filter(
            pl.col("developer_id") == developer_id
        )

        records = developer_events.to_dicts()

        if not records:
            continue

        start = records[0]["timestamp"]
        previous = start
        count = 1

        for record in records[1:]:
            current = record["timestamp"]

            gap = (current - previous).total_seconds() / 60

            if gap > gap_minutes:
                end = previous
                duration = (end - start).total_seconds() / 60

                if duration > 0:
                    sessions.append({
                        "developer_id": developer_id,
                        "session_start": start,
                        "session_end": end,
                        "duration_minutes": round(duration, 2),
                        "activity_count": count,
                    })

                start = current
                count = 1
            else:
                count += 1

            previous = current

        duration = (previous - start).total_seconds() / 60

        if duration > 0:
            sessions.append({
                "developer_id": developer_id,
                "session_start": start,
                "session_end": previous,
                "duration_minutes": round(duration, 2),
                "activity_count": count,
            })

    session_df = pl.DataFrame(sessions)

    if session_df.height == 0:
        raise ValueError("No valid coding sessions were identified.")

    # Count Slack messages inside each observed session.
    interruption_counts = []

    slack_records = slack.to_dicts()

    for session in sessions:
        count = sum(
            1 for event in slack_records
            if event["developer_id"] == session["developer_id"]
            and session["session_start"]
            <= event["timestamp"]
            <= session["session_end"]
        )

        interruption_counts.append(count)

    session_df = session_df.with_columns(
        pl.Series(
            "slack_event_count",
            interruption_counts
        )
    )

    session_df = session_df.with_columns([
        (
            pl.col("duration_minutes")
            >= settings.FLOW_MINIMUM_MINUTES
        ).alias("is_long_focus_session"),

        (
            pl.col("duration_minutes")
            >= settings.FLOW_MINIMUM_MINUTES
        ).cast(pl.Float64).mul(100).alias("flow_score"),
    ])

    output = settings.CURATED_DATA_PATH / "flow_sessions.parquet"
    output.parent.mkdir(parents=True, exist_ok=True)

    session_df.write_parquet(output)

    print(f"[FLOW] Identified {session_df.height} sessions")

    return session_df


if __name__ == "__main__":
    calculate_flow_sessions()
