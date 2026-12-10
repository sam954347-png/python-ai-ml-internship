import pandas as pd
df = pd.read_csv("clean.csv")
df["age_group"] = pd.cut(df["age"], bins=[0,19,21,25,100],
                         labels=["18-19","20-21","22-25","26+"],
                         include_lowest=True)
print(df["age_group"].value_counts(sort=False))
