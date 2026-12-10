import pandas as pd
import numpy as np

def clean_data(data):
    x = data.copy()
    x.columns = x.columns.str.strip().str.lower().str.replace(" ", "_")
    for c in ["student_id", "name", "department", "gender", "city"]:
        x[c] = x[c].astype("string").str.strip()
    x["name"] = x["name"].str.title()
    x["department"] = x["department"].str.upper()
    x["gender"] = x["gender"].str.lower().replace({"m":"Male","male":"Male","f":"Female","female":"Female"})
    x["city"] = x["city"].str.title()
    for c in ["age", "marks", "attendance"]:
        x[c] = pd.to_numeric(x[c], errors="coerce")
    x["admission_date"] = pd.to_datetime(x["admission_date"], errors="coerce", dayfirst=True)
    x = x.drop_duplicates("student_id")
    x.loc[~x["age"].between(16,60), "age"] = np.nan
    x.loc[~x["marks"].between(0,100), "marks"] = np.nan
    x.loc[~x["attendance"].between(0,100), "attendance"] = np.nan
    for c in ["age","marks","attendance"]:
        med = x.groupby("department")[c].transform("median")
        x[c] = x[c].fillna(med).fillna(x[c].median())
    x["city"] = x["city"].fillna("Unknown")
    x["gender"] = x["gender"].fillna("Unknown")
    return x.reset_index(drop=True)

raw = pd.read_csv("messy_students.csv")
clean = clean_data(raw)
clean.to_csv("clean.csv", index=False, date_format="%Y-%m-%d")
print("Saved clean.csv")
print(clean.isna().sum())
