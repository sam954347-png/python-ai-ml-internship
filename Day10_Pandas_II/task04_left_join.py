import pandas as pd
df = pd.read_csv("clean.csv")
students = df[["student_id","name","department"]].copy()
marks = df[["student_id","marks","attendance"]].copy()
extra = pd.DataFrame([{"student_id":"S999","name":"Demo Student","department":"CSE"}])
students = pd.concat([students, extra], ignore_index=True)
merged = students.merge(marks, on="student_id", how="left")
print(merged.tail())
print("S999 stays in a left join even without matching marks.")
