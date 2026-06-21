import sqlite3
import pandas as pd


DB_NAME = "sleep_history.db"


def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sleep_score INTEGER,
        quality TEXT,
        sleep_duration REAL,
        stress INTEGER,
        exercise INTEGER,
        screen_time REAL,
        caffeine TEXT,
        interruptions TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def insert_prediction(
    score,
    quality,
    sleep_duration,
    stress,
    exercise,
    screen_time,
    caffeine,
    interruptions
):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO history (
        sleep_score,
        quality,
        sleep_duration,
        stress,
        exercise,
        screen_time,
        caffeine,
        interruptions
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        score,
        quality,
        sleep_duration,
        stress,
        exercise,
        screen_time,
        caffeine,
        interruptions
    ))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_NAME)

    query = """
    SELECT *
    FROM history
    ORDER BY timestamp ASC
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df


def clear_history():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM history")

    conn.commit()
    conn.close()