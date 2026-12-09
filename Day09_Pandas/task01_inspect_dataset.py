import pandas as pd

df = pd.read_csv("students.csv")
print(df.head())
df.info()
print(df.describe())
