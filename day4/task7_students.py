
from collections import defaultdict

students = [
    {"name": "Arun", "marks": 85, "dept": "AI"},
    {"name": "Bala", "marks": 70, "dept": "CSE"},
    {"name": "David", "marks": 95, "dept": "AI"},
    {"name": "Ram", "marks": 80, "dept": "CSE"}
]

# Sort students by marks
sorted_students = sorted(
    students,
    key=lambda x: x["marks"],
    reverse=True
)

print("Students Sorted by Marks:")

for s in sorted_students:
    print(s)

# Group students by department
groups = defaultdict(list)

for s in students:
    groups[s["dept"]].append(s["name"])

print("\nDepartment Groups:")

for dept, names in groups.items():
    print(dept, ":", names)
