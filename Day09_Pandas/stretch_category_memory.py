import pandas as pd

df = pd.read_csv("students.csv")
before = df["department"].memory_usage(deep=True)
df["department"] = df["department"].astype("category")
after = df["department"].memory_usage(deep=True)
print("Before:", before, "bytes")
print("After:", after, "bytes")
print("Dtype:", df["department"].dtype)
