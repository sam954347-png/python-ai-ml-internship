from bot import get_reply
from storage import load_history, save_history
from utils import show_title

HISTORY_FILE = "chat_history.json"


def main():
    show_title()
    history = load_history(HISTORY_FILE)

    while True:
        message = input("You (exit to stop): ")
        if message.lower() == "exit":
            break

        reply = get_reply(message)
        print(reply)
        history.append({"user": message, "bot": reply})

    save_history(HISTORY_FILE, history)
    print("History saved.")


if __name__ == "__main__":
    main()
