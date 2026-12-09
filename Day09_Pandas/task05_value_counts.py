import pandas as pd

df = pd.read_csv("students.csv")
for column in ["department", "gender", "grade"]:
    if column == "grade":
        df["percentage"] = df[["maths", "science", "english"]].mean(axis=1)
        df["grade"] = pd.cut(df["percentage"],
                             bins=[-1, 59.999, 74.999, 89.999, 100],
                             labels=["C or below", "B", "A", "A+"])
    print(f"\n{column} counts:")
    print(df[column].value_counts())
