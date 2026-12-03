
rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

matrix = []

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input("Enter element: ")))
    matrix.append(row)

while True:
    print("\n--- TASK 7 MENU ---")
    print("1. Row Sum")
    print("2. Column Sum")
    print("3. Transpose")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        for i in range(rows):
            print("Row", i + 1, "Sum:", sum(matrix[i]))

    elif ch == 2:
        for j in range(cols):
            total = 0
            for i in range(rows):
                total += matrix[i][j]
            print("Column", j + 1, "Sum:", total)

    elif ch == 3:
        print("Transpose:")
        for j in range(cols):
            for i in range(rows):
                print(matrix[i][j], end=" ")
            print()

    elif ch == 4:
        break

    else:
        print("Invalid choice")
