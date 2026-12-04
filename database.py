import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "taxiconnect.db"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db

def init_db():
    with get_connection() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS taxi_ranks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            area TEXT NOT NULL,
            province TEXT NOT NULL DEFAULT 'Gauteng',
            address TEXT,
            latitude REAL,
            longitude REAL,
            verification_status TEXT NOT NULL DEFAULT 'unverified'
              CHECK (verification_status IN ('unverified','community_reported','verified')),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS routes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            origin TEXT NOT NULL,
            destination TEXT NOT NULL,
            boarding_rank_id INTEGER REFERENCES taxi_ranks(id),
            transfer_point TEXT,
            estimated_fare_cents INTEGER,
            fare_updated_at TEXT,
            notes TEXT,
            verification_status TEXT NOT NULL DEFAULT 'unverified'
              CHECK (verification_status IN ('unverified','community_reported','verified')),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE INDEX IF NOT EXISTS idx_routes_origin ON routes(origin);
        CREATE INDEX IF NOT EXISTS idx_routes_destination ON routes(destination);
        """)
