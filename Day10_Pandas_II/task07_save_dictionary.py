from pathlib import Path
import pandas as pd

df = pd.read_csv("clean.csv")
text = """# Data Dictionary — clean.csv

| Column | Meaning | Type |
|---|---|---|
| student_id | Unique student identifier | String |
| name | Student name | String |
| department | Department | CSE, IT, ECE |
| gender | Standardised gender | Male, Female |
| age | Student age | Numeric |
| marks | Marks out of 100 | Numeric |
| attendance | Attendance percentage | Numeric |
| admission_date | Admission date | Date |
| city | Student city | String |

Cleaning: trim whitespace; standardise categories; convert numeric and date
types; remove duplicate student IDs; mark impossible values missing; fill
numeric missing values with department median then overall median.
"""
Path("data_dictionary.md").write_text(text, encoding="utf-8")
print("data_dictionary.md created. clean.csv has", len(df), "records.")
