class ChatBot:
    def __init__(self, name):
        self.name = name
        self.history = []

    def add_message(self, role, content):
        self.history.append({"role": role, "content": content})

    def get_reply(self, message):
        self.add_message("user", message)
        reply = f"You said: {message}"
        self.add_message("bot", reply)
        return reply

    def show_history(self):
        print("\nChat history:")
        for item in self.history:
            print(f"{item['role']}: {item['content']}")


bot = ChatBot("PyBot")
print(f"Welcome! I am {bot.name}. Type 'exit' to stop.")

while True:
    message = input("You: ")
    if message.lower() == "exit":
        break
    print("Bot:", bot.get_reply(message))

bot.show_history()
