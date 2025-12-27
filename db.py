import sqlite3

conn = sqlite3.connect("superstore.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS latency_logs (
    model_name TEXT,
    latency_ms REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
