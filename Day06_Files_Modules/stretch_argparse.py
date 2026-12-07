import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description="Simple command-line chatbot")
parser.add_argument("--name", default="PyBot", help="Chatbot name")
parser.add_argument("--history-file", default="chat_history.json",
                    help="JSON history filename")
args = parser.parse_args()

path = Path(args.history_file)
try:
    history = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
except (json.JSONDecodeError, OSError):
    print("Could not load history; starting with empty history.")
    history = []

print(f"Welcome! I am {args.name}. Type exit to stop.")
while True:
    message = input("You: ")
    if message.lower() == "exit":
        break
    reply = f"You said: {message}"
    print(args.name + ":", reply)
    history.append({"user": message, "bot": reply})

path.write_text(json.dumps(history, indent=4), encoding="utf-8")
print("History saved to", path)
