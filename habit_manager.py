
from datetime import date, datetime

from storage import load_data, save_data


VALID_FREQUENCIES = ["daily", "weekdays", "weekly"]


def get_habits():
    """Return all saved habits."""
    return load_data()["habits"]


def add_habit(name, frequency):
    """Create and save a new habit."""

    name = name.strip()
    frequency = frequency.lower().strip()

    if not name:
        raise ValueError("Habit name cannot be empty.")

    if frequency not in VALID_FREQUENCIES:
        raise ValueError("Invalid habit frequency.")

    data = load_data()

    for habit in data["habits"]:
        if habit["name"].lower() == name.lower():
            raise ValueError("This habit already exists.")

    new_id = max(
        (habit["id"] for habit in data["habits"]),
        default=0
    ) + 1

    new_habit = {
        "id": new_id,
        "name": name,
        "frequency": frequency,
        "created_at": date.today().isoformat(),
        "check_ins": []
    }

    data["habits"].append(new_habit)
    save_data(data)

    return new_habit


def update_habit(habit_id, new_name, new_frequency):
    """Update an existing habit."""

    new_name = new_name.strip()
    new_frequency = new_frequency.lower().strip()

    if not new_name:
        raise ValueError("Habit name cannot be empty.")

    if new_frequency not in VALID_FREQUENCIES:
        raise ValueError("Invalid habit frequency.")

    data = load_data()

    target = None

    for habit in data["habits"]:
        if habit["id"] == habit_id:
            target = habit
            break

    if target is None:
        raise ValueError("Habit not found.")

    for habit in data["habits"]:
        if (
            habit["id"] != habit_id
            and habit["name"].lower() == new_name.lower()
        ):
            raise ValueError("Another habit has this name.")

    target["name"] = new_name
    target["frequency"] = new_frequency

    save_data(data)
    return target


def delete_habit(habit_id):
    """Delete a habit using its ID."""

    data = load_data()
    original_count = len(data["habits"])

    data["habits"] = [
        habit for habit in data["habits"]
        if habit["id"] != habit_id
    ]

    if len(data["habits"]) == original_count:
        raise ValueError("Habit not found.")

    save_data(data)
    return True


def check_in_habit(habit_id, check_date=None):
    """Record a habit completion with a timestamp."""

    if check_date is None:
        check_date = date.today()

    if isinstance(check_date, datetime):
        raise ValueError("Please provide a date, not a datetime.")

    if isinstance(check_date, str):
        try:
            check_date = date.fromisoformat(check_date)
        except ValueError as error:
            raise ValueError("Please provide a valid date.") from error

    if not isinstance(check_date, date):
        raise ValueError("Please provide a valid date.")

    if check_date > date.today():
        raise ValueError("Future check-ins are not allowed.")

    data = load_data()

    habit = next(
        (
            item for item in data["habits"]
            if item["id"] == habit_id
        ),
        None
    )

    if habit is None:
        raise ValueError("Habit not found.")

    if habit["frequency"] == "weekdays" and check_date.weekday() >= 5:
        raise ValueError("Weekday habits cannot be checked in on weekends.")

    if habit["frequency"] == "weekly":
        selected_week = check_date.isocalendar()[:2]

        for entry in habit["check_ins"]:
            existing_date = date.fromisoformat(entry["date"])

            if existing_date.isocalendar()[:2] == selected_week:
                raise ValueError(
                    "This habit is already completed for this week."
                )

    else:
        for entry in habit["check_ins"]:
            if entry["date"] == check_date.isoformat():
                raise ValueError(
                    "This habit is already completed for this date."
                )

    check_in = {
        "date": check_date.isoformat(),
        "completed_at": datetime.now().astimezone().isoformat()
    }

    habit["check_ins"].append(check_in)

    save_data(data)

    return check_in
