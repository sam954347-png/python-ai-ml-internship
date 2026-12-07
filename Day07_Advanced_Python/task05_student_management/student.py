class Student:
    def __init__(self, roll_number, name, marks):
        self.roll_number = str(roll_number)
        self.name = name.strip()
        self.marks = float(marks)

        if not self.roll_number or not self.name:
            raise ValueError("Roll number and name cannot be empty.")
        if not 0 <= self.marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")

    def to_dict(self):
        return {
            "roll_number": self.roll_number,
            "name": self.name,
            "marks": self.marks
        }
