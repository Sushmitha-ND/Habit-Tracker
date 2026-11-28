
import unittest
import tempfile
from pathlib import Path
from datetime import date, datetime, timedelta
from unittest.mock import patch

import storage
from habit_manager import (
    add_habit,
    get_habits,
    update_habit,
    delete_habit,
    check_in_habit
)


class TestHabitManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_dir.name) / "test_habits.json"

        self.storage_patch = patch.object(
            storage, "DATA_FILE", self.test_file
        )
        self.storage_patch.start()

    def tearDown(self):
        self.storage_patch.stop()
        self.temp_dir.cleanup()

    def test_add_habit(self):
        habit = add_habit("Reading", "daily")

        self.assertEqual(habit["name"], "Reading")
        self.assertEqual(habit["frequency"], "daily")
        self.assertEqual(len(get_habits()), 1)

    def test_duplicate_habit_name(self):
        add_habit("Reading", "daily")

        with self.assertRaises(ValueError):
            add_habit("reading", "weekly")

    def test_invalid_frequency(self):
        with self.assertRaises(ValueError):
            add_habit("Reading", "monthly")

    def test_empty_habit_name(self):
        with self.assertRaises(ValueError):
            add_habit("   ", "daily")

    def test_update_habit(self):
        habit = add_habit("Reading", "daily")

        updated = update_habit(
            habit["id"], "Writing", "weekdays"
        )

        self.assertEqual(updated["name"], "Writing")
        self.assertEqual(updated["frequency"], "weekdays")

    def test_delete_habit(self):
        habit = add_habit("Reading", "daily")

        self.assertTrue(delete_habit(habit["id"]))
        self.assertEqual(len(get_habits()), 0)

    def test_delete_missing_habit(self):
        with self.assertRaises(ValueError):
            delete_habit(999)

    def test_check_in_records_timestamp(self):
        habit = add_habit("Reading", "daily")

        result = check_in_habit(habit["id"], date.today())

        self.assertEqual(result["date"], date.today().isoformat())
        self.assertIn("completed_at", result)

        timestamp = datetime.fromisoformat(
            result["completed_at"]
        )
        self.assertIsNotNone(timestamp.tzinfo)

    def test_duplicate_daily_check_in(self):
        habit = add_habit("Reading", "daily")
        check_in_habit(habit["id"], date.today())

        with self.assertRaises(ValueError):
            check_in_habit(habit["id"], date.today())

    def test_future_check_in_rejected(self):
        habit = add_habit("Reading", "daily")
        future_date = date.today() + timedelta(days=1)

        with self.assertRaises(ValueError):
            check_in_habit(habit["id"], future_date)

    def test_weekday_habit_rejects_weekend(self):
        habit = add_habit("Exercise", "weekdays")

        saturday = date(2026, 11, 28)

        with self.assertRaises(ValueError):
            check_in_habit(habit["id"], saturday)

    def test_weekly_duplicate_check_in(self):
        habit = add_habit("Planning", "weekly")

        check_in_habit(habit["id"], date(2026, 11, 23))

        with self.assertRaises(ValueError):
            check_in_habit(habit["id"], date(2026, 11, 25))

    def test_json_persistence(self):
        habit = add_habit("Reading", "daily")

        saved_habits = get_habits()

        self.assertEqual(saved_habits[0]["id"], habit["id"])
        self.assertTrue(self.test_file.exists())


if __name__ == "__main__":
    unittest.main()
