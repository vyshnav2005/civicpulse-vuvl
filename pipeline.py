import sqlite3
from collections.abc import Iterable, Mapping


def load_month(
    connection: sqlite3.Connection,
    month: str,
    rows: Iterable[Mapping[str, str | int]],
) -> None:
    """Load issue rows for YYYY-MM, updating existing issues by their source ID."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS fact_issue (
            issue_id INTEGER PRIMARY KEY,
            created_at TEXT NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            location TEXT NOT NULL,
            status TEXT NOT NULL
        )
        """
    )
    monthly_rows = [
        (
            row["issue_id"],
            row["created_at"],
            row["title"],
            row["category"],
            row["location"],
            row["status"],
        )
        for row in rows
        if str(row["created_at"]).startswith(month)
    ]
    connection.executemany(
        """
        INSERT INTO fact_issue (
            issue_id, created_at, title, category, location, status
        )
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(issue_id) DO UPDATE SET
            created_at = excluded.created_at,
            title = excluded.title,
            category = excluded.category,
            location = excluded.location,
            status = excluded.status
        """,
        monthly_rows,
    )
