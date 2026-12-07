import time
from functools import wraps


def timer(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{function.__name__} took {elapsed:.6f} seconds")
        return result
    return wrapper


@timer
def calculate_sum():
    print("Sum:", sum(range(1, 100001)))


@timer
def greet(name):
    print("Hello", name)


calculate_sum()
greet("Arun")
