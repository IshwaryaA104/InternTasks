# Task 3 - Web Traffic Analytics

## Objective
Analyze website traffic to understand visitor sources, device usage, engagement, and conversions.

## Dataset
`data/web_traffic.csv` is a small synthetic sample dataset created for learning and demonstration. It contains date, traffic source, device, sessions, page views, bounce rate, average session duration, and conversions.

## Tools
- Python
- Pandas
- Matplotlib

## How to run
1. Install Python.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Run:
   `python analyze_traffic.py`

## Analysis performed
- Validates and cleans the dataset.
- Calculates total sessions, page views, conversions, weighted bounce rate, conversion rate, and pages per session.
- Compares sessions by traffic source and device.
- Displays daily session trends.
- Exports charts, cleaned data, summaries, and a text report to `outputs/`.

## Project structure
```text
Task3_Web_Traffic_Analytics/
├── data/
│   └── web_traffic.csv
├── outputs/
├── analyze_traffic.py
├── requirements.txt
└── README.md
```

## Note
The included data is synthetic and is not actual website analytics or real customer information.
