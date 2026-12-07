class InvalidMarksError(Exception):
    """Raised when marks are outside the valid range 0 to 100."""


def validate_marks(marks):
    if not 0 <= marks <= 100:
        raise InvalidMarksError("Marks must be between 0 and 100.")
    return marks


try:
    value = float(input("Enter student marks: "))
    validate_marks(value)
    print("Valid marks:", value)
except ValueError:
    print("Please enter a number.")
except InvalidMarksError as error:
    print("Invalid marks:", error)
