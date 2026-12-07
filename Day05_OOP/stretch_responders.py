class KeywordResponder:
    def reply(self, message):
        text = message.lower()
        if "hello" in text:
            return "Hello! How can I help?"
        if "name" in text:
            return "I am PyBot."
        return None


class FallbackResponder:
    def reply(self, message):
        return "Sorry, I did not understand. Please try again."


class ChatBot:
    def __init__(self, responders):
        self.responders = responders

    def get_reply(self, message):
        for responder in self.responders:
            answer = responder.reply(message)
            if answer is not None:
                return answer
        return "No response available."


bot = ChatBot([KeywordResponder(), FallbackResponder()])
while True:
    message = input("You (exit to stop): ")
    if message.lower() == "exit":
        break
    print("Bot:", bot.get_reply(message))
