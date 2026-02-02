# database/models.py

from database.db import get_connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS confidence_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            semantic_score REAL,
            completeness_score REAL,
            safety_score REAL,
            final_score REAL,
            confidence_band TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
def insert_result(data: dict):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO confidence_results (
            question, answer,
            semantic_score, completeness_score, safety_score,
            final_score, confidence_band
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["question"],
        data["answer"],
        data["semantic"],
        data["completeness"],
        data["safety"],
        data["final_score"],
        data["band"]
    ))

    conn.commit()
    conn.close()


def fetch_recent_results(limit=10):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT question, final_score, confidence_band, created_at
        FROM confidence_results
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()
    return rows
