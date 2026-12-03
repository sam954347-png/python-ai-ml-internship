
while True:
    print("\n--- FIZZBUZZ MENU ---")
    print("1. Run FizzBuzz")
    print("2. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter N: "))

        for i in range(1, n + 1):
            if i % 3 == 0 and i % 5 == 0:
                print("FizzBuzz")
            elif i % 3 == 0:
                print("Fizz")
            elif i % 5 == 0:
                print("Buzz")
            else:
                print(i)

    elif ch == 2:
        break

    else:
        print("Invalid choice")
