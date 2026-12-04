
# Recursive Factorial
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)


# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Assert checks
assert factorial(5) == 120
assert factorial(0) == 1

assert fibonacci(0) == 0
assert fibonacci(1) == 1
assert fibonacci(6) == 8

print("Factorial of 5:", factorial(5))
print("Fibonacci of 6:", fibonacci(6))

print("All test cases passed!")
