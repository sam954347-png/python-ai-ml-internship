# Data Dictionary — `clean.csv`

| Column | Meaning | Type / allowed values |
|---|---|---|
| `student_id` | Unique student identifier | String |
| `name` | Student name, trimmed and title-cased | String |
| `department` | Student department | CSE, IT, ECE |
| `gender` | Standardised gender label | Male, Female |
| `age` | Student age | Numeric years; plausible range 16–60 |
| `marks` | Student marks | Numeric, 0–100 |
| `attendance` | Attendance percentage | Numeric, 0–100 |
| `admission_date` | Admission date | Datetime |
| `city` | Student city | String |
| `age_group` | Derived age interval | 18-19, 20-21, 22-25, 26+ |

## Cleaning rules
- Trim whitespace and standardise text categories.
- Convert numeric columns and dates to appropriate types.
- Remove duplicate student IDs, keeping the first record.
- Treat age outside 16–60 and marks/attendance outside 0–100 as invalid.
- Fill numeric missing values with department median, then overall median.
- Fill missing city and gender with `Unknown`.
- `age_group` is derived with `pd.cut()`.

This is a synthetic practice dataset. Cleaning and imputation decisions should be reviewed before applying them to real institutional data.
