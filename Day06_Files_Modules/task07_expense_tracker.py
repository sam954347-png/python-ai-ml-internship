import csv
from datetime import datetime
from pathlib import Path

FILE = Path("expenses.csv")


def add_expense(date, category, amount):
    new_file = not FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if new_file:
            writer.writerow(["date", "category", "amount"])
        writer.writerow([date, category, amount])


def show_monthly_total(month):
    total = 0.0
    if not FILE.exists():
        print("No expenses recorded.")
        return

    with FILE.open("r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["date"].startswith(month):
                total += float(row["amount"])

    print(f"Total expenses for {month}: Rs.{total:.2f}")


while True:
    print("\n1. Add expense  2. Monthly total  3. Exit")
    choice = input("Choice: ")

    if choice == "1":
        date = input("Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            category = input("Category: ")
            amount = float(input("Amount: "))
            if amount <= 0:
                raise ValueError
            add_expense(date, category, amount)
            print("Expense saved.")
        except ValueError:
            print("Enter a valid date and positive amount.")
    elif choice == "2":
        month = input("Month (YYYY-MM): ")
        show_monthly_total(month)
    elif choice == "3":
        break
    else:
        print("Invalid choice.")
