import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def divide(a, b):
    try:
        result = a / b
        logging.info("Division completed successfully.")
        return result
    except ZeroDivisionError:
        logging.exception("Attempted division by zero.")
        return None


print("Result:", divide(10, 2))
print("Result:", divide(10, 0))
print("Check app.log for log messages.")
