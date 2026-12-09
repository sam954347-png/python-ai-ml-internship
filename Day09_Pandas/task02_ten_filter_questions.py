import pandas as pd

df = pd.read_csv("students.csv")
questions = {
    "CSE students": df[df["department"] == "CSE"],
    "Maths above 80": df[df["maths"] > 80],
    "CSE and maths above 80": df[(df["department"] == "CSE") & (df["maths"] > 80)],
    "Attendance at least 85": df[df["attendance"] >= 85],
    "Science below 70": df[df["science"] < 70],
    "Female students": df[df["gender"] == "F"],
    "Maths or science at least 90": df[(df["maths"] >= 90) | (df["science"] >= 90)],
    "IT or ECE students": df[df["department"].isin(["IT", "ECE"])],
    "Attendance 70 to 90": df[df["attendance"].between(70, 90)],
    "At least 75 in all subjects": df[(df[["maths", "science", "english"]] >= 75).all(axis=1)]
}
for question, result in questions.items():
    print("\n" + question)
    print(result[["name", "department", "maths", "science", "english"]])
