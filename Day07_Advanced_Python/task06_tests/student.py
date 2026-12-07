class Student:
    def __init__(self, name, marks):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")
        self.name = name
        self.marks = marks

    def has_passed(self):
        return self.marks >= 40

    def grade(self):
        if self.marks >= 90:
            return "A"
        if self.marks >= 75:
            return "B"
        if self.marks >= 60:
            return "C"
        if self.marks >= 40:
            return "D"
        return "F"
