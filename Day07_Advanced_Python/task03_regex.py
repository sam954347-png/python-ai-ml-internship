import re

text = """
Contact Arun at arun@example.com or priya@gmail.com.
Phone numbers: 9876543210, +91-9876543210.
Dates: 07-12-2026 and 2026/12/07.
"""

emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
phones = re.findall(r"(?:\+91[- ]?)?[6-9]\d{9}", text)
dates = re.findall(r"\b(?:\d{2}-\d{2}-\d{4}|\d{4}/\d{2}/\d{2})\b", text)

print("Emails:", emails)
print("Phone numbers:", phones)
print("Dates:", dates)
