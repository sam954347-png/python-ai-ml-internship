
balance = 5000

print("===== ATM MENU =====")
print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")
print("4. Exit")

choice = int(input("Enter your choice: "))

match choice:

    case 1:
        print("Current Balance:", balance)

    case 2:
        amount = int(input("Enter deposit amount: "))

        if amount > 0:
            balance += amount
            print("Deposit Successful!")
            print("New Balance:", balance)
        else:
            print("Invalid amount")

    case 3:
        amount = int(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Invalid amount")
        elif amount <= balance:
            balance -= amount
            print("Withdrawal Successful!")
            print("Remaining Balance:", balance)
        else:
            print("Insufficient Balance!")

    case 4:
        print("Thank you for using our ATM!")

    case _:
        print("Invalid Choice")
