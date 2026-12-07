class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def enroll(self, student):
        if student not in self.students:
            self.students.append(student)
            student.courses.append(self)
            print(f"{student.name} enrolled in {self.course_name}.")
        else:
            print("Student is already enrolled.")


class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number
        self.courses = []

    def show_courses(self):
        print(f"\nCourses of {self.name}:")
        if not self.courses:
            print("No courses enrolled.")
        for course in self.courses:
            print("-", course.course_name)


student1 = Student("Arun", 101)
python_course = Course("Python")
ai_course = Course("Artificial Intelligence")
python_course.enroll(student1)
ai_course.enroll(student1)
student1.show_courses()
