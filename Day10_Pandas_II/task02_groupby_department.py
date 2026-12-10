import pandas as pd
df = pd.read_csv("clean.csv")
summary = df.groupby("department").agg(
    average_marks=("marks","mean"),
    student_count=("student_id","count"),
    highest_marks=("marks","max")
).reset_index()
print(summary)
print("\nTop scorers:")
print(df.loc[df.groupby("department")["marks"].idxmax(),
             ["department","name","marks"]].sort_values("department"))
