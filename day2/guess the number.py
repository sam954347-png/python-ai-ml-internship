
import random

secret = random.randint(1, 20)
attempts = 5

print("Guess a number between 1 and 20")

while attempts > 0:

    guess = int(input("Enter your guess: "))

    if guess == secret:
        print("Correct! You won!")
        break

    elif guess < secret:
        print("Too low! Try higher.")

    else:
        print("Too high! Try lower.")

    attempts -= 1
    print("Attempts remaining:", attempts)

if attempts == 0 and guess != secret:
    print("Game Over!")
    print("The number was:", secret)
