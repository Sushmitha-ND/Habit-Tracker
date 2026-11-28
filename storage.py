
import json
from pathlib import Path

# Locate the JSON file in the project folder
DATA_FILE = Path(__file__).resolve().parent / "habits.json"


def load_data():
    """Load saved habit data from the JSON file."""

    if not DATA_FILE.exists():
        return {"habits": []}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict) or not isinstance(
            data.get("habits"), list
        ):
            raise ValueError("Invalid habit data structure.")

        return data

    except json.JSONDecodeError as error:
        raise ValueError(
            "The habit data file contains invalid JSON."
        ) from error


def save_data(data):
    """Save habit data to the JSON file."""

    if not isinstance(data, dict) or not isinstance(
        data.get("habits"), list
    ):
        raise ValueError("Invalid habit data structure.")

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
