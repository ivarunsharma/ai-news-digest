import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'digest.db')


def get_connection():
    """Create and return a database connection."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    """Create tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT NOT NULL,
            url         TEXT UNIQUE NOT NULL,
            source      TEXT,
            topic       TEXT,
            summary     TEXT,
            fetched_at  TEXT DEFAULT (datetime('now'))
        )
    """)
    conn.commit()
    conn.close()


def save_article(title: str, url: str, source: str, topic: str, summary: str):
    """Save a single article. Skips if URL already exists."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO articles (title, url, source, topic, summary)
            VALUES (?, ?, ?, ?, ?)
        """, (title, url, source, topic, summary))
        conn.commit()
    except sqlite3.IntegrityError:
        pass  # duplicate URL, skip silently
    finally:
        conn.close()


def get_articles(topic: str = None, limit: int = 50) -> list:
    """Fetch saved articles, optionally filtered by topic."""
    conn = get_connection()
    cursor = conn.cursor()
    if topic and topic != "All":
        cursor.execute("""
            SELECT title, url, source, topic, summary, fetched_at
            FROM articles
            WHERE topic = ?
            ORDER BY fetched_at DESC
            LIMIT ?
        """, (topic, limit))
    else:
        cursor.execute("""
            SELECT title, url, source, topic, summary, fetched_at
            FROM articles
            ORDER BY fetched_at DESC
            LIMIT ?
        """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [
        {"title": r[0], "url": r[1], "source": r[2],
         "topic": r[3], "summary": r[4], "fetched_at": r[5]}
        for r in rows
    ]


def get_topics() -> list:
    """Return all distinct topics saved in the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT topic FROM articles ORDER BY topic")
    rows = cursor.fetchall()
    conn.close()
    return ["All"] + [r[0] for r in rows]


def get_total_count() -> int:
    """Return total number of articles saved."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM articles")
    count = cursor.fetchone()[0]
    conn.close()
    return count