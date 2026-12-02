
name = input("What is your name? ")
mood = input("How are you feeling today? ").lower()

print(f"Hello, {name}!")

if mood == "happy":
    print(f"That's great, {name}! Keep smiling!")

elif mood == "sad":
    print(f"Don't worry, {name}. Better days are coming!")

elif mood == "angry":
    print(f"Take a deep breath, {name}. Stay calm!")

elif mood == "tired":
    print(f"Take some rest, {name}!")

else:
    print(f"Thanks for sharing your mood, {name}!")

print("Have a wonderful day!")
