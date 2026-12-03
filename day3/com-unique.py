
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

set1 = set(list1)
set2 = set(list2)

while True:
    print("\n--- TASK 6 MENU ---")
    print("1. Display Lists")
    print("2. Common Elements")
    print("3. Unique Elements")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        print("List 1:", list1)
        print("List 2:", list2)

    elif ch == 2:
        print("Common:", set1 & set2)

    elif ch == 3:
        print("Unique:", set1 ^ set2)

    elif ch == 4:
        break

    else:
        print("Invalid choice")
