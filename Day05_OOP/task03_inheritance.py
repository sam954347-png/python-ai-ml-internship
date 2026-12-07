class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        print(f"I am {self.name}, aged {self.age}.")


class Student(Person):
    def __init__(self, name, age, roll_number):
        super().__init__(name, age)
        self.roll_number = roll_number

    def describe(self):
        print(f"Student: {self.name}, Age: {self.age}, Roll No: {self.roll_number}")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def describe(self):
        print(f"Teacher: {self.name}, Age: {self.age}, Subject: {self.subject}")


people = [
    Student("Arun", 20, 101),
    Teacher("Meena", 35, "Python")
]

for person in people:
    person.describe()
