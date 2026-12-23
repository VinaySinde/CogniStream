
CREATE TABLE IF NOT EXISTS flow_sessions
(
    developer_id String,
    session_start DateTime64(3, 'UTC'),
    session_end DateTime64(3, 'UTC'),
    duration_minutes Float64,
    activity_count UInt32,
    slack_event_count UInt32,
    is_long_focus_session UInt8,
    flow_score Float64
)
ENGINE = MergeTree()
PARTITION BY toYYYYMM(session_start)
ORDER BY (developer_id, session_start);
