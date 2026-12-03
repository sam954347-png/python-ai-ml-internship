
tasks = []

while True:
    print("\n--- TASK 5 MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Mark Done")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        task = input("Enter task: ")
        tasks.append([task, False])

    elif ch == 2:
        for i in range(len(tasks)):
            if tasks[i][1]:
                status = "Done"
            else:
                status = "Pending"

            print(i + 1, tasks[i][0], status)

    elif ch == 3:
        num = int(input("Enter task number: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task removed")
        else:
            print("Invalid task number")

    elif ch == 4:
        num = int(input("Enter task number: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1][1] = True
            print("Task completed")
        else:
            print("Invalid task number")

    elif ch == 5:
        break

    else:
        print("Invalid choice")
