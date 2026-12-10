import pandas as pd
df = pd.read_csv("clean.csv")
q1, q3 = df["marks"].quantile([0.25,0.75])
iqr = q3 - q1
low, high = q1 - 1.5*iqr, q3 + 1.5*iqr
outliers = df[(df["marks"] < low) | (df["marks"] > high)]
filtered = df[(df["marks"] >= low) & (df["marks"] <= high)]
print("Outliers:\n", outliers[["student_id","name","marks"]])
print("Before:\n", df["marks"].describe())
print("After:\n", filtered["marks"].describe())
