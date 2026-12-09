import pandas as pd

df = pd.read_csv("students.csv")
subjects = ["maths", "science", "english"]
df["percentage"] = df[subjects].mean(axis=1)

def grade(value):
    if value >= 90: return "A"
    if value >= 75: return "B"
    if value >= 60: return "C"
    if value >= 40: return "D"
    return "F"

df["grade"] = df["percentage"].apply(grade)
df["result"] = df[subjects].ge(40).all(axis=1).map({True: "Pass", False: "Fail"})
print(df[["name", "percentage", "grade", "result"]])
