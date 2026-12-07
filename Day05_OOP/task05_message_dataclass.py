from dataclasses import dataclass
from datetime import datetime


@dataclass
class Message:
    role: str
    content: str
    timestamp: str


class ChatBot:
    def __init__(self):
        self.history = []

    def add_message(self, role, content):
        message = Message(
            role=role,
            content=content,
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
        self.history.append(message)

    def get_reply(self, text):
        self.add_message("user", text)
        reply = f"Hello! You typed: {text}"
        self.add_message("bot", reply)
        return reply

    def show_history(self):
        for message in self.history:
            print(message)


bot = ChatBot()
while True:
    text = input("You (exit to stop): ")
    if text.lower() == "exit":
        break
    print("Bot:", bot.get_reply(text))

print("\nHistory:")
bot.show_history()
