
items = [
    {"item": "Pen", "price": 10, "qty": 5},
    {"item": "Book", "price": 50, "qty": 2},
    {"item": "Pencil", "price": 5, "qty": 4}
]

# Calculate total using list comprehension
total = sum([x["price"] * x["qty"] for x in items])

print("----- BILL -----")

for x in items:
    amount = x["price"] * x["qty"]

    print(x["item"], "=", amount)

print("Total Bill:", total)
