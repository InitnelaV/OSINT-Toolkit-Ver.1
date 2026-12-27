import sqlite3

from datetime import datetime


def init_database():

    conn = sqlite3.connect(
        "history.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS searches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            search_date TEXT,
            search_value TEXT,
            search_type TEXT
        )
    """)

    conn.commit()

    conn.close()


def save_search(
    value,
    search_type
):

    conn = sqlite3.connect(
        "history.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO searches (
            search_date,
            search_value,
            search_type
        )
        VALUES (?, ?, ?)
    """, (
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        value,
        search_type
    ))

    conn.commit()

    conn.close()


def get_history():

    conn = sqlite3.connect(
        "history.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            search_date,
            search_value,
            search_type
        FROM searches
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows