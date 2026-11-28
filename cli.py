
from datetime import date, datetime

from habit_manager import (
    get_habits,
    add_habit,
    update_habit,
    delete_habit,
    check_in_habit
)

from streak_calculator import (
    calculate_current_streak,
    calculate_longest_streak,
    calculate_monthly_rate
)


FREQUENCIES = {
    "1": "daily",
    "2": "weekdays",
    "3": "weekly"
}


def get_habit_by_id(habit_id):
    """Find a habit using its ID."""

    for habit in get_habits():
        if habit["id"] == habit_id:
            return habit

    return None


def display_habits():
    """Display all saved habits."""

    habits = get_habits()

    if not habits:
        print("\nNo habits found. Add your first habit!")
        return

    print("\n========== YOUR HABITS ==========")

    for habit in habits:
        print(
            f"\nID: {habit['id']}"
            f"\nName: {habit['name']}"
            f"\nFrequency: {habit['frequency']}"
            f"\nTotal check-ins: {len(habit['check_ins'])}"
        )


def display_statistics():
    """Display detailed statistics for all habits."""

    habits = get_habits()

    if not habits:
        print("\nNo habits available. Add a habit first!")
        return

    print("\n========== HABIT STATISTICS ==========")

    for habit in habits:
        current = calculate_current_streak(habit)
        longest = calculate_longest_streak(habit)
        monthly = calculate_monthly_rate(habit)

        print(f"\n{habit['name']}")
        print("-" * 35)
        print(f"Frequency: {habit['frequency']}")
        print(f"Current streak: {current}")
        print(f"Longest streak: {longest}")
        print(f"Monthly completion: {monthly}%")
        print(f"Total check-ins: {len(habit['check_ins'])}")


def choose_frequency():
    """Ask the user to select a habit frequency."""

    print("\nChoose frequency:")
    print("1. Daily")
    print("2. Weekdays")
    print("3. Weekly")

    choice = input("Enter choice: ").strip()

    if choice not in FREQUENCIES:
        print("Invalid frequency choice.")
        return None

    return FREQUENCIES[choice]


def add_new_habit():
    """Create a new habit."""

    name = input("\nEnter habit name: ")
    frequency = choose_frequency()

    if frequency is None:
        return

    habit = add_habit(name, frequency)

    print(f"\nHabit '{habit['name']}' added successfully!")


def record_check_in():
    """Record a completion for today or a past date."""

    display_habits()

    if not get_habits():
        return

    try:
        habit_id = int(input("\nEnter habit ID: "))

        selected_date = input(
            "Enter completion date (YYYY-MM-DD), "
            "or press Enter for today: "
        ).strip()

        if selected_date:
            selected_date = date.fromisoformat(selected_date)
        else:
            selected_date = date.today()

        check_in = check_in_habit(habit_id, selected_date)

        print("\nCheck-in recorded successfully!")
        print("Completion date:", check_in["date"])
        print("Recorded at:", check_in["completed_at"])

    except ValueError as error:
        print("\nError:", error)


def edit_habit():
    """Edit an existing habit."""

    display_habits()

    if not get_habits():
        return

    habit_id = int(input("\nEnter habit ID to edit: "))

    if get_habit_by_id(habit_id) is None:
        print("\nHabit not found.")
        return

    name = input("Enter new habit name: ")
    frequency = choose_frequency()

    if frequency is None:
        return

    update_habit(habit_id, name, frequency)

    print("\nHabit updated successfully!")


def remove_habit():
    """Delete a habit after confirmation."""

    display_habits()

    if not get_habits():
        return

    habit_id = int(input("\nEnter habit ID to delete: "))

    if get_habit_by_id(habit_id) is None:
        print("\nHabit not found.")
        return

    confirmation = input(
        "Are you sure you want to delete this habit? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        delete_habit(habit_id)
        print("\nHabit deleted successfully!")
    else:
        print("\nDeletion cancelled.")


def main():
    """Main application menu."""

    while True:
        print("\n========== HABIT TRACKER ==========")
        print("1. Add a habit")
        print("2. View all habits")
        print("3. Check in a habit")
        print("4. Edit a habit")
        print("5. Delete a habit")
        print("6. View habit statistics")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                add_new_habit()

            elif choice == "2":
                display_habits()

            elif choice == "3":
                record_check_in()

            elif choice == "4":
                edit_habit()

            elif choice == "5":
                remove_habit()

            elif choice == "6":
                display_statistics()

            elif choice == "7":
                print("\nThank you for using Habit Tracker!")
                break

            else:
                print("\nInvalid choice. Please select 1–7.")

        except ValueError as error:
            print("\nError:", error)

        except Exception as error:
            print("\nUnexpected error:", error)


if __name__ == "__main__":
    main()
