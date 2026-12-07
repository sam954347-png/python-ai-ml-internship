import csv
from pathlib import Path

INPUT_FILE = Path("students.csv")
OUTPUT_FILE = Path("report.csv")


def create_sample_file():
    if not INPUT_FILE.exists():
        with INPUT_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "marks"])
            writer.writeheader()
            writer.writerows([
                {"name": "Arun", "marks": 85},
                {"name": "Priya", "marks": 92},
                {"name": "Kumar", "marks": 78}
            ])


def main():
    create_sample_file()
    with INPUT_FILE.open("r", newline="", encoding="utf-8") as file:
        students = [
            {"name": row["name"], "marks": float(row["marks"])}
            for row in csv.DictReader(file)
        ]

    if not students:
        print("No student records found.")
        return

    average = sum(s["marks"] for s in students) / len(students)
    topper = max(students, key=lambda s: s["marks"])

    print("Student count:", len(students))
    print(f"Average marks: {average:.2f}")
    print("Topper:", topper["name"], "-", topper["marks"])

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Count", "Average", "Topper", "Topper Marks"])
        writer.writerow([len(students), round(average, 2),
                         topper["name"], topper["marks"]])

    print("Report written to report.csv")


if __name__ == "__main__":
    main()
