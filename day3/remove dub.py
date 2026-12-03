
numbers = []

n = int(input("Enter number of elements: "))

for i in range(n):
    numbers.append(int(input("Enter number: ")))

while True:
    print("\n--- TASK 4 MENU ---")
    print("1. Display Original List")
    print("2. Remove Duplicates")
    print("3. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        print("Original list:", numbers)

    elif ch == 2:
        unique = []

        for num in numbers:
            if num not in unique:
                unique.append(num)

        print("Without duplicates:", unique)

    elif ch == 3:
        break

    else:
        print("Invalid choice")
