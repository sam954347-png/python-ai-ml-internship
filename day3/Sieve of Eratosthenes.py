
while True:
    print("\n--- SIEVE MENU ---")
    print("1. Find Prime Numbers")
    print("2. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter N: "))

        prime = [True] * (n + 1)

        if n >= 0:
            prime[0] = False
        if n >= 1:
            prime[1] = False

        for i in range(2, int(n ** 0.5) + 1):
            if prime[i]:
                for j in range(i * i, n + 1, i):
                    prime[j] = False

        for i in range(2, n + 1):
            if prime[i]:
                print(i, end=" ")

    elif ch == 2:
        break

    else:
        print("Invalid choice")
