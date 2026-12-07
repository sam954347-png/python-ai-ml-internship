import json
from pathlib import Path


def load_history(filename):
    path = Path(filename)
    if not path.exists():
        return []
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def save_history(filename, history):
    Path(filename).write_text(
        json.dumps(history, indent=4), encoding="utf-8"
    )
