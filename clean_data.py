"""
Task 1: Data Cleaning & Structural Validation
Run: python src/clean_data.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "data" / "raw_customers.csv"
OUTPUT_FILE = ROOT / "data" / "cleaned_customers.csv"
REPORT_FILE = ROOT / "data" / "cleaning_report.txt"

df = pd.read_csv(INPUT_FILE)
initial_rows = len(df)

# Standardize text fields
for col in ["customer_id", "name", "email", "gender"]:
    df[col] = df[col].astype("string").str.strip()

df["email"] = df["email"].str.lower()
df["gender"] = df["gender"].replace({
    "F": "Female", "M": "Male", "f": "Female", "m": "Male"
})

# Remove exact duplicate records
before_duplicates = len(df)
df = df.drop_duplicates()
duplicates_removed = before_duplicates - len(df)

# Convert numeric fields safely; invalid values become missing
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["purchase_amount"] = (
    df["purchase_amount"].astype("string")
    .str.replace(",", "", regex=False)
    .str.strip()
)
df["purchase_amount"] = pd.to_numeric(df["purchase_amount"], errors="coerce")

# Parse dates using flexible parsing
df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce", dayfirst=True)

# Validate fields
df.loc[~df["email"].str.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", na=False), "email"] = pd.NA
df.loc[~df["age"].between(13, 100), "age"] = pd.NA
df.loc[df["purchase_amount"] < 0, "purchase_amount"] = pd.NA
df.loc[~df["gender"].isin(["Female", "Male", "Other"]), "gender"] = pd.NA

# Fill missing values with transparent, simple rules
df["age"] = df["age"].fillna(df["age"].median())
df["purchase_amount"] = df["purchase_amount"].fillna(df["purchase_amount"].median())
df["gender"] = df["gender"].fillna("Not Specified")

# Keep records with essential customer ID and name
df = df.dropna(subset=["customer_id", "name"])
df["age"] = df["age"].round().astype(int)
df["purchase_amount"] = df["purchase_amount"].round(2)
df["signup_date"] = df["signup_date"].dt.strftime("%Y-%m-%d")

df.to_csv(OUTPUT_FILE, index=False)

report = [
    "DATA CLEANING REPORT",
    "--------------------",
    f"Rows before cleaning: {initial_rows}",
    f"Exact duplicate rows removed: {duplicates_removed}",
    f"Rows after cleaning: {len(df)}",
    f"Missing values after cleaning: {int(df.isna().sum().sum())}",
    "",
    "Cleaning actions:",
    "- Trimmed whitespace and standardized email casing.",
    "- Standardized gender labels.",
    "- Removed exact duplicate records.",
    "- Converted age and purchase amount to numeric values.",
    "- Parsed signup dates and marked invalid dates as missing.",
    "- Validated email format, age range, gender, and non-negative purchase amount.",
    "- Filled missing numeric values with the median and missing gender with 'Not Specified'.",
]
REPORT_FILE.write_text("\n".join(report), encoding="utf-8")
print("\n".join(report))
print(f"\nCleaned file saved to: {OUTPUT_FILE}")
