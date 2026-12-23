
CREATE TABLE IF NOT EXISTS developers
(
    developer_id String,
    developer_name String,
    team_id String,
    team_name String,
    role String,
    experience_years UInt8,
    work_location String,
    timezone String
)
ENGINE = MergeTree()
ORDER BY (team_id, developer_id);
