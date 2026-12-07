import os
from dotenv import load_dotenv

load_dotenv()

bot_name = os.getenv("BOT_NAME", "DefaultBot")
welcome_message = os.getenv("WELCOME_MESSAGE", "Welcome!")

print(f"{welcome_message} I am {bot_name}.")
