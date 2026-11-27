# Task 1: Data Cleaning & Structural Validation

## Objective
Transform a raw customer dataset into a consistent, analysis-ready dataset by handling duplicate rows, missing values, inconsistent formats, and invalid values.

## Tools
- Python
- Pandas

## Project structure
```text
task1_data_cleaning_validation/
├── data/
│   ├── raw_customers.csv
│   ├── cleaned_customers.csv   # generated after running the script
│   └── cleaning_report.txt     # generated after running the script
├── src/
│   └── clean_data.py
├── requirements.txt
└── README.md
```

## How to run
1. Install Python 3.9 or later.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Run:
   `python src/clean_data.py`

## Cleaning steps
1. Trim whitespace and standardize email text.
2. Standardize gender labels (F/M to Female/Male).
3. Remove exact duplicate records.
4. Convert age and purchase amount to numeric values.
5. Parse dates and flag invalid dates.
6. Validate email format, age range, gender, and purchase amount.
7. Fill missing numeric values using the median and missing gender using `Not Specified`.
8. Export the cleaned CSV and a text report.

## Dataset note
The included customer data is synthetic and created only for this learning project. It does not contain real customer information.

## Expected output
The script creates `data/cleaned_customers.csv` and `data/cleaning_report.txt`.
