
from datetime import date, timedelta
import calendar


# ---------------------------------------------------------
# DATE AND CHECK-IN HELPERS
# ---------------------------------------------------------

def get_completed_dates(habit, today=None):
    """
    Return unique, valid check-in dates.

    Supports check-ins stored as:
    {"date": "2026-11-27"}
    or
    "2026-11-27"

    Future dates are ignored.
    """

    if today is None:
        today = date.today()

    completed = set()

    for entry in habit.get("check_ins", []):
        try:
            if isinstance(entry, dict):
                raw_date = entry.get("date")
            elif isinstance(entry, str):
                raw_date = entry
            else:
                continue

            if not raw_date:
                continue

            parsed_date = date.fromisoformat(str(raw_date)[:10])

            if parsed_date <= today:
                completed.add(parsed_date)

        except (ValueError, TypeError):
            continue

    return completed


def get_scheduled_dates(frequency, start_date, end_date):
    """
    Return scheduled dates between two dates.

    Daily:
        Every calendar day.

    Weekdays:
        Monday to Friday.

    Weekly:
        Not handled here because weekly habits use
        calendar-week calculations.
    """

    dates = []
    current = start_date

    while current <= end_date:

        if frequency == "daily":
            dates.append(current)

        elif frequency == "weekdays" and current.weekday() < 5:
            dates.append(current)

        current += timedelta(days=1)

    return dates


def get_week_start(day):
    """Return the Monday of the given calendar week."""

    return day - timedelta(days=day.weekday())


def get_completed_weeks(habit, today=None):
    """Return unique calendar weeks with at least one check-in."""

    completed_dates = get_completed_dates(habit, today)

    return {
        get_week_start(day)
        for day in completed_dates
    }


# ---------------------------------------------------------
# LONGEST STREAK
# ---------------------------------------------------------

def calculate_longest_streak(habit, today=None):
    """
    Calculate the longest historical streak.

    Daily:
        Consecutive calendar days.

    Weekdays:
        Consecutive scheduled weekdays.
        Weekends do not break the streak.

    Weekly:
        Consecutive calendar weeks.
    """

    if today is None:
        today = date.today()

    frequency = habit.get("frequency", "").lower()

    if frequency not in ("daily", "weekdays", "weekly"):
        return 0

    # Weekly streak calculation
    if frequency == "weekly":

        completed_weeks = sorted(
            get_completed_weeks(habit, today)
        )

        longest = 0
        current = 0
        previous = None

        for week in completed_weeks:

            if previous is None:
                current = 1

            elif week - previous == timedelta(days=7):
                current += 1

            else:
                current = 1

            longest = max(longest, current)
            previous = week

        return longest

    # Daily and weekday streak calculation
    completed = get_completed_dates(habit, today)

    if not completed:
        return 0

    scheduled = get_scheduled_dates(
        frequency,
        min(completed),
        max(completed),
    )

    longest = 0
    current = 0

    for scheduled_day in scheduled:

        if scheduled_day in completed:
            current += 1
            longest = max(longest, current)

        else:
            current = 0

    return longest


# ---------------------------------------------------------
# CURRENT STREAK
# ---------------------------------------------------------

def calculate_current_streak(habit, today=None):
    """
    Calculate the currently active streak.

    Today's check-in can remain pending.

    For daily habits:
        If today is incomplete, yesterday must be completed.

    For weekday habits:
        Weekends are excluded from the schedule.

    For weekly habits:
        The current calendar week can remain pending.
        The previous week must be completed if the
        current week has not yet been completed.
    """

    if today is None:
        today = date.today()

    frequency = habit.get("frequency", "").lower()

    if frequency not in ("daily", "weekdays", "weekly"):
        return 0

    completed = get_completed_dates(habit, today)

    if not completed:
        return 0

    # Weekly current streak
    if frequency == "weekly":

        completed_weeks = get_completed_weeks(habit, today)

        current_week = get_week_start(today)

        # If this week has a check-in, start from this week.
        if current_week in completed_weeks:
            anchor_week = current_week

        else:
            # Otherwise, the previous week must be completed.
            anchor_week = current_week - timedelta(days=7)

            if anchor_week not in completed_weeks:
                return 0

        streak = 0
        expected_week = anchor_week

        while expected_week in completed_weeks:
            streak += 1
            expected_week -= timedelta(days=7)

        return streak

    # Daily and weekday current streak
    scheduled = get_scheduled_dates(
        frequency,
        min(completed),
        today,
    )

    if not scheduled:
        return 0

    # Allow today's check-in to remain pending.
    if today in scheduled and today not in completed:

        scheduled_before_today = [
            day for day in scheduled
            if day < today
        ]

        if not scheduled_before_today:
            return 0

        anchor_day = scheduled_before_today[-1]

    else:
        anchor_day = scheduled[-1]

    # If the latest required scheduled day was missed,
    # the current streak is broken.
    if anchor_day not in completed:
        return 0

    streak = 0

    for scheduled_day in reversed(scheduled):

        if scheduled_day > anchor_day:
            continue

        if scheduled_day in completed:
            streak += 1

        else:
            break

    return streak


# ---------------------------------------------------------
# MONTHLY COMPLETION RATE
# ---------------------------------------------------------

def calculate_monthly_rate(habit, year=None, month=None):
    """
    Calculate monthly completion percentage.

    Daily:
        Completed days / scheduled days.

    Weekdays:
        Completed weekdays / scheduled weekdays.

    Weekly:
        Completed calendar weeks / calendar weeks
        intersecting the selected month.

    A weekly check-in counts for its entire calendar
    week, including weeks crossing month boundaries.
    """

    today = date.today()

    if year is None:
        year = today.year

    if month is None:
        month = today.month

    frequency = habit.get("frequency", "").lower()

    if frequency not in ("daily", "weekdays", "weekly"):
        return 0.0

    try:
        first_day = date(year, month, 1)

    except ValueError:
        return 0.0

    last_day_number = calendar.monthrange(year, month)[1]
    last_day = date(year, month, last_day_number)

    # Do not count future days in the current month.
    if year == today.year and month == today.month:
        last_day = today

    # A month entirely in the future has no completion rate.
    if last_day < first_day:
        return 0.0

    completed = get_completed_dates(habit, today)

    # Weekly completion calculation
    if frequency == "weekly":

        weeks_in_month = set()
        current = first_day

        while current <= last_day:

            weeks_in_month.add(
                get_week_start(current)
            )

            current += timedelta(days=1)

        completed_weeks = {
            get_week_start(day)
            for day in completed
        }

        if not weeks_in_month:
            return 0.0

        completed_count = len(
            weeks_in_month.intersection(completed_weeks)
        )

        return round(
            completed_count / len(weeks_in_month) * 100,
            2,
        )

    # Daily and weekday completion calculation
    scheduled = get_scheduled_dates(
        frequency,
        first_day,
        last_day,
    )

    if not scheduled:
        return 0.0

    completed_count = sum(
        1 for day in scheduled
        if day in completed
    )

    return round(
        completed_count / len(scheduled) * 100,
        2,
    )
