Task 1: Data Cleaning & Structural Validation
Objective
Clean a raw customer dataset by handling duplicate records, missing values, inconsistent formats, and invalid values.
Tools
Python 3.9+
Pandas
Repository files
raw_customers.csv — original synthetic dataset
clean_data.py — data-cleaning program
cleaned_customers.csv — cleaned dataset output
cleaning_report.txt — summary of cleaning operations
requirements.txt — Python dependency
README.md — project documentation
How to run
Install the dependency:
pip install -r requirements.txt
Run the program from the repository root:
python clean_data.py
The program reads raw_customers.csv and creates or updates cleaned_customers.csv and cleaning_report.txt in the same folder.
Cleaning process
Trim whitespace and standardize email casing.
Standardize gender labels (F/M to Female/Male).
Remove exact duplicate rows.
Convert age and purchase amount to numeric values.
Parse signup dates and identify invalid dates.
Validate email format, age range, gender, and non-negative purchase amount.
Fill missing numeric values with the median and missing gender with Not Specified.
Export the cleaned dataset and a cleaning report.
Dataset
The included customer records are synthetic sample data created for this learning project. They are not real customer records.
