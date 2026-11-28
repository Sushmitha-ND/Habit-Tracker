
import unittest
from datetime import date

from streak_calculator import (
    calculate_current_streak,
    calculate_longest_streak,
    calculate_monthly_rate,
    get_scheduled_dates,
)


class TestStreakCalculator(unittest.TestCase):

    def test_daily_consecutive_streak(self):
        habit = {
            "frequency": "daily",
            "check_ins": [
                {"date": "2026-11-25"},
                {"date": "2026-11-26"},
            ],
        }
        self.assertEqual(
            calculate_current_streak(habit, date(2026, 11, 27)), 2
        )

    def test_daily_broken_streak(self):
        habit = {
            "frequency": "daily",
            "check_ins": [{"date": "2026-11-24"}],
        }
        self.assertEqual(
            calculate_current_streak(habit, date(2026, 11, 27)), 0
        )

    def test_daily_longest_streak(self):
        habit = {
            "frequency": "daily",
            "check_ins": [
                {"date": "2026-11-20"},
                {"date": "2026-11-21"},
                {"date": "2026-11-23"},
                {"date": "2026-11-24"},
                {"date": "2026-11-25"},
            ],
        }
        self.assertEqual(
            calculate_longest_streak(habit, date(2026, 11, 27)), 3
        )

    def test_weekends_do_not_break_weekday_streak(self):
        habit = {
            "frequency": "weekdays",
            "check_ins": [
                {"date": "2026-11-26"},
                {"date": "2026-11-27"},
            ],
        }
        self.assertEqual(
            calculate_current_streak(habit, date(2026, 11, 29)), 2
        )

    def test_missed_weekday_breaks_streak(self):
        habit = {
            "frequency": "weekdays",
            "check_ins": [{"date": "2026-11-20"}],
        }
        self.assertEqual(
            calculate_current_streak(habit, date(2026, 11, 24)), 0
        )

    def test_weekly_consecutive_streak(self):
        habit = {
            "frequency": "weekly",
            "check_ins": [
                {"date": "2026-11-09"},
                {"date": "2026-11-16"},
            ],
        }
        self.assertEqual(
            calculate_current_streak(habit, date(2026, 11, 27)), 2
        )

    def test_missed_week_breaks_weekly_streak(self):
        habit = {
            "frequency": "weekly",
            "check_ins": [{"date": "2026-11-09"}],
        }
        self.assertEqual(
            calculate_current_streak(habit, date(2026, 11, 27)), 0
        )

    def test_daily_monthly_completion(self):
        habit = {
            "frequency": "daily",
            "check_ins": [
                {"date": "2026-10-01"},
                {"date": "2026-10-02"},
            ],
        }
        result = calculate_monthly_rate(habit, 2026, 10)
        self.assertEqual(result, round(2 / 31 * 100, 2))

    def test_weekday_monthly_completion(self):
        habit = {
            "frequency": "weekdays",
            "check_ins": [
                {"date": "2026-10-01"},
                {"date": "2026-10-02"},
            ],
        }
        result = calculate_monthly_rate(habit, 2026, 10)

        scheduled = get_scheduled_dates(
            "weekdays",
            date(2026, 10, 1),
            date(2026, 10, 31),
        )
        expected = round(2 / len(scheduled) * 100, 2)
        self.assertEqual(result, expected)

    def test_weekly_month_boundary(self):
        habit = {
            "frequency": "weekly",
            "check_ins": [{"date": "2026-09-28"}],
        }
        result = calculate_monthly_rate(habit, 2026, 10)
        self.assertEqual(result, 20.0)

    def test_future_dates_are_ignored(self):
        habit = {
            "frequency": "daily",
            "check_ins": [
                {"date": "2026-11-25"},
                {"date": "2026-11-30"},
            ],
        }
        self.assertEqual(
            calculate_longest_streak(habit, date(2026, 11, 27)), 1
        )

    def test_invalid_dates_are_ignored(self):
        habit = {
            "frequency": "daily",
            "check_ins": [
                {"date": "2026-11-25"},
                {"date": "invalid-date"},
                {"date": "2026-11-26"},
            ],
        }
        self.assertEqual(
            calculate_longest_streak(habit, date(2026, 11, 27)), 2
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
