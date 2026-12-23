
CREATE TABLE IF NOT EXISTS events
(
    event_id String,
    developer_id String,
    team_name String,
    event_type String,
    timestamp DateTime64(3, 'UTC'),
    source String
)
ENGINE = MergeTree()
PARTITION BY toYYYYMM(timestamp)
ORDER BY (developer_id, timestamp, source);
