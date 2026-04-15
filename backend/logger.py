import sqlite3
import datetime
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "logs", "predictions.db")


def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_hash TEXT NOT NULL,
            predicted_class TEXT NOT NULL,
            confidence REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_hash TEXT NOT NULL,
            correct INTEGER NOT NULL,
            correct_class TEXT,
            timestamp TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def log_prediction(image_hash: str, predicted_class: str, confidence: float):
    init_db()
    conn = get_connection()
    conn.execute(
        "INSERT INTO predictions (image_hash, predicted_class, confidence, timestamp) VALUES (?, ?, ?, ?)",
        (image_hash, predicted_class, confidence, datetime.datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def submit_feedback(image_hash: str, correct: bool, correct_class: str = None):
    init_db()
    conn = get_connection()
    conn.execute(
        "INSERT INTO feedback (image_hash, correct, correct_class, timestamp) VALUES (?, ?, ?, ?)",
        (image_hash, int(correct), correct_class, datetime.datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def get_recent_logs(limit: int = 20):
    init_db()
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM predictions ORDER BY timestamp DESC LIMIT ?", (limit,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_stats():
    init_db()
    conn = get_connection()

    total = conn.execute("SELECT COUNT(*) as c FROM predictions").fetchone()["c"]
    today = conn.execute(
        "SELECT COUNT(*) as c FROM predictions WHERE timestamp >= ?",
        (datetime.date.today().isoformat(),)
    ).fetchone()["c"]

    top_classes = conn.execute("""
        SELECT predicted_class, COUNT(*) as count
        FROM predictions
        GROUP BY predicted_class
        ORDER BY count DESC
        LIMIT 5
    """).fetchall()

    feedback_stats = conn.execute("""
        SELECT
            COUNT(*) as total,
            SUM(correct) as correct
        FROM feedback
    """).fetchone()

    conn.close()

    accuracy_from_feedback = None
    if feedback_stats["total"] and feedback_stats["total"] > 0:
        accuracy_from_feedback = round(
            100 * feedback_stats["correct"] / feedback_stats["total"], 1
        )

    return {
        "total_predictions": total,
        "predictions_today": today,
        "top_predicted_classes": [dict(r) for r in top_classes],
        "feedback_total": feedback_stats["total"] or 0,
        "user_accuracy": accuracy_from_feedback
    }
