import json
from pathlib import Path

FILE = Path("chat_history.json")


def save_history(history):
    try:
        FILE.write_text(json.dumps(history, indent=4), encoding="utf-8")
        print("Chat history saved.")
    except OSError as error:
        print("Could not save file:", error)


def load_history():
    if not FILE.exists():
        print("History file not found. Starting with empty history.")
        return []

    try:
        return json.loads(FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("The JSON file is corrupted. Starting with empty history.")
        return []
    except OSError as error:
        print("Could not read file:", error)
        return []


history = load_history()
while True:
    message = input("Enter message (exit to save): ")
    if message.lower() == "exit":
        break
    history.append({"role": "user", "content": message})

save_history(history)
print("Loaded history:", history)
