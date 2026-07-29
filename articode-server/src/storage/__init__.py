import os
import aiosqlite
from pathlib import Path

from src.config import settings


_db: aiosqlite.Connection | None = None


async def _get_db() -> aiosqlite.Connection:
    global _db
    if _db is None:
        db_path = os.path.expanduser(settings.db_path)
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        _db = await aiosqlite.connect(db_path)
        _db.row_factory = aiosqlite.Row
        await _init()
    return _db


async def _init():
    db = await _get_db()
    await db.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            issue_id TEXT NOT NULL,
            rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
            comment TEXT,
            created_at TEXT DEFAULT (datetime('now'))
        )
    """)
    await db.commit()


async def save_feedback(issue_id: str, rating: int, comment: str | None = None) -> int:
    db = await _get_db()
    cursor = await db.execute(
        "INSERT INTO feedback (issue_id, rating, comment) VALUES (?, ?, ?)",
        (issue_id, rating, comment),
    )
    await db.commit()
    return cursor.lastrowid


async def get_feedback_stats() -> dict:
    db = await _get_db()
    row = await db.execute_fetchall(
        "SELECT COUNT(*) as total, AVG(rating) as avg_rating FROM feedback"
    )
    if row:
        total = row[0]["total"]
        avg_rating = round(row[0]["avg_rating"], 2) if row[0]["avg_rating"] else 0.0
    else:
        total = 0
        avg_rating = 0.0
    return {"total": total, "avg_rating": avg_rating}


async def close_db():
    global _db
    if _db:
        await _db.close()
        _db = None
