
import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

from config.settings import settings


SEED = 42
random.seed(SEED)

BASE_TIME = datetime(2026, 11, 1, 9, 0, 0, tzinfo=timezone.utc)

DEVELOPERS = [
    ("DEV001", "Aarav", "Team Alpha", "Backend Engineer"),
    ("DEV002", "Priya", "Team Alpha", "Frontend Engineer"),
    ("DEV003", "Rahul", "Team Alpha", "Data Engineer"),
    ("DEV004", "Ananya", "Team Beta", "Backend Engineer"),
    ("DEV005", "Kiran", "Team Beta", "DevOps Engineer"),
    ("DEV006", "Sneha", "Team Beta", "Frontend Engineer"),
    ("DEV007", "Arjun", "Team Gamma", "ML Engineer"),
    ("DEV008", "Meera", "Team Gamma", "Data Analyst"),
    ("DEV009", "Vikram", "Team Gamma", "QA Engineer"),
    ("DEV010", "Ishita", "Team Delta", "Full Stack Engineer"),
    ("DEV011", "Rohan", "Team Delta", "Backend Engineer"),
    ("DEV012", "Diya", "Team Delta", "DevOps Engineer"),
]

TEAMS = ["Team Alpha", "Team Beta", "Team Gamma", "Team Delta"]

PROJECTS = [
    "Payment Gateway",
    "Customer Portal",
    "Analytics Platform",
    "Inventory Service",
    "Authentication API",
    "Recommendation Engine",
]

REPOSITORIES = [
    "payment-service",
    "frontend-dashboard",
    "analytics-engine",
    "inventory-api",
    "auth-service",
    "recommendation-model",
]

SLACK_CHANNELS = [
    "#engineering",
    "#devops",
    "#backend-team",
    "#frontend-team",
    "#ci-cd-alerts",
    "#project-updates",
]

JIRA_PROJECTS = ["COG", "ENG", "DEV", "OPS"]


def random_timestamp(start=BASE_TIME, days=30):
    offset = random.randint(0, days * 24 * 60 - 1)
    return start + timedelta(minutes=offset)


def write_csv(filename, rows, fieldnames):
    output_path = settings.RAW_DATA_PATH / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"[OK] Generated {filename}: {len(rows)} records")


def generate_developer_profiles():
    rows = []

    for dev_id, name, team, role in DEVELOPERS:
        rows.append({
            "developer_id": dev_id,
            "developer_name": name,
            "team_id": team.replace(" ", "_").upper(),
            "team_name": team,
            "role": role,
            "experience_years": random.randint(1, 8),
            "work_location": random.choice(
                ["Hyderabad", "Bengaluru", "Pune", "Remote"]
            ),
            "employment_type": "Full-time",
            "timezone": "Asia/Kolkata",
            "is_active": True,
        })

    fields = [
        "developer_id", "developer_name", "team_id",
        "team_name", "role", "experience_years",
        "work_location", "employment_type",
        "timezone", "is_active"
    ]

    write_csv("developer_profiles_raw.csv", rows, fields)


def generate_github_events(count=5000):
    rows = []
    event_types = [
        "commit",
        "pull_request",
        "pull_request_review",
        "issue_comment",
        "push",
    ]

    for i in range(1, count + 1):
        dev_id, name, team, role = random.choice(DEVELOPERS)
        event_type = random.choices(
            event_types,
            weights=[45, 20, 15, 10, 10]
        )[0]

        timestamp = random_timestamp()

        rows.append({
            "event_id": f"GH{i:06d}",
            "developer_id": dev_id,
            "team_name": team,
            "event_type": event_type,
            "repository": random.choice(REPOSITORIES),
            "branch_name": random.choice(
                ["main", "develop", "feature/login", "feature/analytics"]
            ),
            "commit_hash": f"{random.getrandbits(40):040x}",
            "pull_request_id": (
                random.randint(100, 9999)
                if event_type in ["pull_request", "pull_request_review"]
                else ""
            ),
            "lines_added": random.randint(0, 300),
            "lines_deleted": random.randint(0, 200),
            "timestamp": timestamp.isoformat(),
            "source": "github",
        })

    fields = [
        "event_id", "developer_id", "team_name", "event_type",
        "repository", "branch_name", "commit_hash",
        "pull_request_id", "lines_added", "lines_deleted",
        "timestamp", "source"
    ]

    write_csv("github_events_raw.csv", rows, fields)


def generate_slack_events(count=4000):
    rows = []

    event_types = [
        "message",
        "mention",
        "notification",
        "ci_cd_alert",
        "deployment_alert",
        "direct_message",
    ]

    for i in range(1, count + 1):
        dev_id, name, team, role = random.choice(DEVELOPERS)
        event_type = random.choices(
            event_types,
            weights=[35, 15, 15, 20, 10, 5]
        )[0]

        automated = event_type in [
            "ci_cd_alert",
            "deployment_alert",
            "notification",
        ]

        timestamp = random_timestamp()

        rows.append({
            "event_id": f"SL{i:06d}",
            "developer_id": dev_id,
            "team_name": team,
            "event_type": event_type,
            "channel": random.choice(SLACK_CHANNELS),
            "message_id": f"MSG{i:06d}",
            "sender_type": "bot" if automated else "human",
            "is_automated": automated,
            "is_mention": event_type == "mention",
            "priority": random.choice(["low", "medium", "high"]),
            "timestamp": timestamp.isoformat(),
            "source": "slack",
        })

    fields = [
        "event_id", "developer_id", "team_name", "event_type",
        "channel", "message_id", "sender_type",
        "is_automated", "is_mention", "priority",
        "timestamp", "source"
    ]

    write_csv("slack_events_raw.csv", rows, fields)


def generate_jira_events(count=3000):
    rows = []

    event_types = [
        "task_created",
        "task_assigned",
        "status_changed",
        "comment_added",
        "task_completed",
        "priority_changed",
    ]

    statuses = [
        "To Do",
        "In Progress",
        "In Review",
        "Blocked",
        "Done",
    ]

    for i in range(1, count + 1):
        dev_id, name, team, role = random.choice(DEVELOPERS)
        timestamp = random_timestamp()

        rows.append({
            "event_id": f"JR{i:06d}",
            "developer_id": dev_id,
            "team_name": team,
            "event_type": random.choice(event_types),
            "jira_issue_id": f"{random.choice(JIRA_PROJECTS)}-{i}",
            "project_name": random.choice(PROJECTS),
            "status": random.choice(statuses),
            "priority": random.choice(
                ["Low", "Medium", "High", "Critical"]
            ),
            "story_points": random.choice([1, 2, 3, 5, 8, 13]),
            "timestamp": timestamp.isoformat(),
            "source": "jira",
        })

    fields = [
        "event_id", "developer_id", "team_name", "event_type",
        "jira_issue_id", "project_name", "status",
        "priority", "story_points", "timestamp", "source"
    ]

    write_csv("jira_events_raw.csv", rows, fields)


def generate_vscode_activity(count=10000):
    rows = []

    event_types = [
        "coding",
        "file_open",
        "file_save",
        "terminal_command",
        "debugging",
        "idle",
        "extension_activity",
    ]

    languages = [
        "Python",
        "Java",
        "JavaScript",
        "TypeScript",
        "SQL",
    ]

    for i in range(1, count + 1):
        dev_id, name, team, role = random.choice(DEVELOPERS)
        event_type = random.choices(
            event_types,
            weights=[40, 15, 15, 8, 10, 7, 5]
        )[0]

        timestamp = random_timestamp()

        rows.append({
            "event_id": f"VS{i:06d}",
            "developer_id": dev_id,
            "team_name": team,
            "event_type": event_type,
            "session_id": f"SESSION_{dev_id}_{i // 20}",
            "file_name": random.choice(
                ["main.py", "app.js", "models.py", "api.py", "query.sql"]
            ),
            "programming_language": random.choice(languages),
            "activity_duration_seconds": random.randint(10, 600),
            "idle_duration_seconds": (
                random.randint(300, 1800)
                if event_type == "idle"
                else 0
            ),
            "timestamp": timestamp.isoformat(),
            "source": "vscode",
        })

    fields = [
        "event_id", "developer_id", "team_name", "event_type",
        "session_id", "file_name", "programming_language",
        "activity_duration_seconds", "idle_duration_seconds",
        "timestamp", "source"
    ]

    write_csv("vscode_activity_raw.csv", rows, fields)


def inject_data_quality_issues():
    """
    Add a few realistic raw-data quality issues for
    demonstrating the cleaning pipeline in Batch 4.
    """

    file_path = settings.RAW_DATA_PATH / "github_events_raw.csv"

    with open(file_path, "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if rows:
        rows[0]["developer_id"] = ""
        rows[1]["timestamp"] = "INVALID_TIMESTAMP"

        # Duplicate an existing record.
        rows.append(rows[2].copy())

    fields = [
        "event_id", "developer_id", "team_name", "event_type",
        "repository", "branch_name", "commit_hash",
        "pull_request_id", "lines_added", "lines_deleted",
        "timestamp", "source"
    ]

    write_csv("github_events_raw.csv", rows, fields)


def generate_all_data():
    print("\n======================================")
    print(" COGNISTREAM RAW DATA GENERATION")
    print("======================================\n")

    settings.RAW_DATA_PATH.mkdir(parents=True, exist_ok=True)

    generate_developer_profiles()
    generate_github_events()
    generate_slack_events()
    generate_jira_events()
    generate_vscode_activity()

    inject_data_quality_issues()

    print("\n======================================")
    print(" RAW DATA GENERATION COMPLETED")
    print("======================================")
    print(f"Dataset directory: {settings.RAW_DATA_PATH}")


if __name__ == "__main__":
    generate_all_data()
