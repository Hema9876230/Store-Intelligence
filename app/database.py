# app/database.py

import sqlite3
import os

print("DB PATH:", os.path.abspath("store.db"))

conn = sqlite3.connect(
    "store.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS events (
    event_id TEXT,
    camera_id TEXT,
    visitor_id TEXT,
    event_type TEXT,
    timestamp TEXT
)
""")

conn.commit()