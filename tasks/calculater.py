a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", round(a + b, 2))
print("Subtraction:", round(a - b, 2))
print("Multiplication:", round(a * b, 2))

if b != 0:
    print("Division:", round(a / b, 2))
    print("Floor Division:", a // b)
    print("Modulus:", a % b)
else:
    print("Division by zero is not allowed.")

print("Power:", round(a ** b, 2))