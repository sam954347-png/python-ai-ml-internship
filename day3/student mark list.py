
marks = []

n = int(input("Enter number of students: "))

for i in range(n):
    m = int(input("Enter marks: "))
    marks.append(m)

while True:
    print("\n--- TASK 3 MENU ---")
    print("1. Average")
    print("2. Highest")
    print("3. Lowest")
    print("4. Above Average")
    print("5. Top 3 Sorted")
    print("6. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        print("Average:", sum(marks) / n)

    elif ch == 2:
        print("Highest:", max(marks))

    elif ch == 3:
        print("Lowest:", min(marks))

    elif ch == 4:
        avg = sum(marks) / n
        for m in marks:
            if m > avg:
                print(m, end=" ")

    elif ch == 5:
        sorted_marks = sorted(marks, reverse=True)
        print("Top 3:", sorted_marks[:3])

    elif ch == 6:
        break

    else:
        print("Invalid choice")
