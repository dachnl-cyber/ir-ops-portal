import json
from pathlib import Path
import sqlite3
import config

SCHEMA = '''
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS incidents;
DROP TABLE IF EXISTS notes;

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL
);

CREATE TABLE incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    severity TEXT NOT NULL,
    status TEXT NOT NULL,
    owner TEXT NOT NULL,
    source_ip TEXT,
    summary TEXT,
    created_at TEXT NOT NULL
);

CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    incident_id INTEGER NOT NULL,
    author TEXT NOT NULL,
    body TEXT NOT NULL,
    created_at TEXT NOT NULL
);
'''

SEED_USERS = [
    ("analyst1", "Summer2025!", "analyst"),
    ("analyst2", "Welcome123", "analyst"),
    ("opslead", "OpsLead!2025", "admin"),
]

def get_conn():
    conn = sqlite3.connect(config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def reset_database():
    Path(config.DATABASE_PATH).parent.mkdir(parents=True, exist_ok=True)
    conn = get_conn()
    conn.executescript(SCHEMA)
    conn.executemany(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        SEED_USERS,
    )

    seed_path = Path(config.DATA_DIR) / "seed_incidents.json"
    incidents = json.loads(seed_path.read_text(encoding="utf-8"))
    conn.executemany(
        '''
        INSERT INTO incidents (title, severity, status, owner, source_ip, summary, created_at)
        VALUES (:title, :severity, :status, :owner, :source_ip, :summary, :created_at)
        ''',
        incidents,
    )
    conn.executemany(
        '''
        INSERT INTO notes (incident_id, author, body, created_at)
        VALUES (?, ?, ?, ?)
        ''',
        [
            (1, "analyst1", "Initial triage completed. User reported suspicious login notification.", "2026-02-14T10:15:00"),
            (2, "analyst2", "Containment pending workstation reimage approval.", "2026-02-17T15:43:00"),
            (3, "opslead", "Need to confirm if export was approved by leadership.", "2026-02-21T08:30:00"),
        ],
    )
    conn.commit()
    conn.close()
