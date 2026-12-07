class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Deposited Rs.{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"Withdrawn Rs.{amount:.2f}")

    def show_balance(self):
        print(f"{self.account_holder}'s balance: Rs.{self.balance:.2f}")


account = BankAccount("Arun", 1000)

while True:
    print("\n1. Deposit  2. Withdraw  3. Balance  4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        account.deposit(float(input("Amount: ")))
    elif choice == "2":
        account.withdraw(float(input("Amount: ")))
    elif choice == "3":
        account.show_balance()
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
