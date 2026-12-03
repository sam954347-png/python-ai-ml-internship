
while True:
    print("\n--- TASK 2 MENU ---")
    print("1. Prime Numbers")
    print("2. Fibonacci Series")
    print("3. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter N: "))

        for num in range(2, n + 1):
            count = 0
            for i in range(1, num + 1):
                if num % i == 0:
                    count += 1

            if count == 2:
                print(num, end=" ")

    elif ch == 2:
        n = int(input("Enter number of terms: "))
        a, b = 0, 1

        for i in range(n):
            print(a, end=" ")
            a, b = b, a + b

    elif ch == 3:
        break

    else:
        print("Invalid choice")
