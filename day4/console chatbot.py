
replies = {
    "hello": "Hello! How are you?",
    "hi": "Hi! Nice to meet you.",
    "name": "I am a Python chatbot.",
    "how are you": "I am fine!",
    "bye": "Goodbye!"
}

while True:
    message = input("You: ").lower()

    if message == "bye":
        print("Bot: Goodbye!")
        break

    found = False

    for keyword in replies:
        if keyword in message:
            print("Bot:", replies[keyword])
            found = True
            break

    if not found:
        print("Bot: Sorry, I don't understand.")
