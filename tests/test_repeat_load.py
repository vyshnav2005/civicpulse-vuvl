import sqlite3
import unittest

from pipeline import load_month


class RepeatLoadTests(unittest.TestCase):
    def test_loading_same_month_twice_keeps_row_count_unchanged(self):
        rows = [
            {
                "issue_id": 1,
                "created_at": "2026-12-03T09:30:00",
                "title": "Blocked drain",
                "category": "Drainage",
                "location": "North Ward",
                "status": "open",
            },
            {
                "issue_id": 2,
                "created_at": "2026-12-10T14:15:00",
                "title": "Broken street light",
                "category": "Electricity",
                "location": "South Ward",
                "status": "in_progress",
            },
        ]

        with sqlite3.connect(":memory:") as connection:
            load_month(connection, "2026-12", rows)
            first_count = connection.execute(
                "SELECT COUNT(*) FROM fact_issue"
            ).fetchone()[0]

            load_month(connection, "2026-12", rows)
            second_count = connection.execute(
                "SELECT COUNT(*) FROM fact_issue"
            ).fetchone()[0]

        print(f"First load: {first_count}; second load: {second_count}")
        self.assertEqual(first_count, 2)
        self.assertEqual(second_count, first_count)


if __name__ == "__main__":
    unittest.main()
