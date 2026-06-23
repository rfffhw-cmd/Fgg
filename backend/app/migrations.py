from __future__ import annotations

from sqlalchemy import inspect, text
from sqlalchemy.engine import Engine

REQUIRED_COLUMNS = {
    "target_languages": "JSON DEFAULT '[]' NOT NULL",
    "multi_speaker": "BOOLEAN DEFAULT 1 NOT NULL",
    "speaker_separation": "BOOLEAN DEFAULT 1 NOT NULL",
    "lip_sync": "BOOLEAN DEFAULT 1 NOT NULL",
    "speed_mode": "VARCHAR(20) DEFAULT 'balanced' NOT NULL",
    "detected_speakers": "INTEGER DEFAULT 0 NOT NULL",
    "speaker_profiles": "JSON DEFAULT '[]' NOT NULL",
    "processing_logs": "JSON DEFAULT '[]' NOT NULL",
    "output_assets": "JSON DEFAULT '[]' NOT NULL",
    "transcript_preview": "TEXT",
    "render_mode": "VARCHAR(32) DEFAULT 'hybrid-demo' NOT NULL",
}


def run_schema_migrations(engine: Engine) -> None:
    inspector = inspect(engine)
    if "projects" not in inspector.get_table_names():
        return

    existing = {column["name"] for column in inspector.get_columns("projects")}
    with engine.begin() as connection:
        for column_name, column_sql in REQUIRED_COLUMNS.items():
            if column_name in existing:
                continue
            connection.execute(text(f"ALTER TABLE projects ADD COLUMN {column_name} {column_sql}"))
