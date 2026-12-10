import pandas as pd
df = pd.read_csv("clean.csv")
pivot = pd.pivot_table(df, values="marks", index="department",
                       columns="gender", aggfunc="mean")
print(pivot)
