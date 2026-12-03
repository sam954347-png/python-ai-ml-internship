
while True:
    print("\n--- TASK 1 MENU ---")
    print("1. Multiplication Table")
    print("2. Right Angle Pattern")
    print("3. Pyramid Pattern")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number: "))
        for i in range(1, 11):
            print(n, "x", i, "=", n * i)

    elif ch == 2:
        n = int(input("Enter rows: "))
        for i in range(1, n + 1):
            print("* " * i)

    elif ch == 3:
        n = int(input("Enter rows: "))
        for i in range(1, n + 1):
            print(" " * (n-i) + "* " * i)

    elif ch == 4:
        break

    else:
        print("Invalid choice")
