
CREATE TABLE IF NOT EXISTS interruptions
(
    event_id String,
    developer_id String,
    team_name String,
    event_type String,
    timestamp DateTime64(3, 'UTC'),
    is_automated UInt8,
    priority String
)
ENGINE = MergeTree()
PARTITION BY toYYYYMM(timestamp)
ORDER BY (developer_id, timestamp);
