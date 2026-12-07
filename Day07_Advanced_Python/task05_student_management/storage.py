import json
from pathlib import Path

FILE = Path("students.json")


def load_students():
    if not FILE.exists():
        return []
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError("Student data must be a list.")
        return data
    except (json.JSONDecodeError, OSError, ValueError):
        print("Warning: Could not read student data. Starting empty.")
        return []


def save_students(students):
    FILE.write_text(json.dumps(students, indent=4), encoding="utf-8")
