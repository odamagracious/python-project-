"""Loading and saving data (JSON)."""
import json
import os

from student import Student

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "students.json")


def load_students(path=DATA_FILE):
    """Load students from JSON. Returns an empty list if the file is missing or damaged."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        return [Student.from_dict(item) for item in raw]
    except FileNotFoundError:
        print("No data file found yet - starting with an empty database.")
        return []
    except (json.JSONDecodeError, KeyError) as err:
        print(f"Data file is damaged ({err}). Starting empty; the old file was not changed until you save.")
        return []


def save_students(students, path=DATA_FILE):
    """Write all students to JSON. Returns True on success."""
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump([s.to_dict() for s in students], f, indent=4)
    except OSError as err:
        print(f"Could not save data: {err}")
        return False
    else:
        return True
