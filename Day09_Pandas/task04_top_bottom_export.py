import pandas as pd

df = pd.read_csv("students.csv")
df["percentage"] = df[["maths", "science", "english"]].mean(axis=1)
top5 = df.nlargest(5, "percentage")
bottom5 = df.nsmallest(5, "percentage")
top5.to_csv("top5_students.csv", index=False)
bottom5.to_csv("bottom5_students.csv", index=False)
print("Top 5:\n", top5)
print("Bottom 5:\n", bottom5)
print("CSV files exported.")
