import logging
from student import Student
from storage import load_students, save_students

logging.basicConfig(
    filename="student_management.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    students = load_students()

    while True:
        print("\\n===== Student Management =====")
        print("1. Add student")
        print("2. View students")
        print("3. Search student")
        print("4. Delete student")
        print("5. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                roll = input("Roll number: ")
                name = input("Name: ")
                marks = float(input("Marks (0-100): "))

                if any(s["roll_number"] == roll for s in students):
                    print("Roll number already exists.")
                    continue

                student = Student(roll, name, marks)
                students.append(student.to_dict())
                save_students(students)
                logging.info("Added student %s", roll)
                print("Student added.")

            elif choice == "2":
                if not students:
                    print("No students found.")
                for s in students:
                    print(s)

            elif choice == "3":
                roll = input("Enter roll number: ")
                found = next((s for s in students
                              if s["roll_number"] == roll), None)
                print(found if found else "Student not found.")

            elif choice == "4":
                roll = input("Enter roll number to delete: ")
                old_count = len(students)
                students = [s for s in students if s["roll_number"] != roll]
                if len(students) < old_count:
                    save_students(students)
                    logging.info("Deleted student %s", roll)
                    print("Student deleted.")
                else:
                    print("Student not found.")

            elif choice == "5":
                save_students(students)
                print("Data saved. Goodbye!")
                break
            else:
                print("Invalid choice.")

        except ValueError as error:
            logging.exception("Invalid student input")
            print("Error:", error)
        except OSError as error:
            logging.exception("File operation failed")
            print("File error:", error)


if __name__ == "__main__":
    main()
