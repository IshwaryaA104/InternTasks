# Task 4 - Geospatial Data Analysis

## Objective
Explore sample location data using latitude and longitude, compare visits across locations and categories, and calculate approximate distances from a reference point.

## Dataset
`data/locations.csv` contains synthetic sample locations in Tamil Nadu with latitude, longitude, category, and visit counts. It is created for learning and is not live or official data.

## Tools
- Python
- Pandas
- Matplotlib

## How to run
1. Install Python.
2. Install packages: `pip install -r requirements.txt`
3. Run: `python analyze_geospatial.py`

## Analysis
- Removes duplicate and invalid records.
- Summarizes visits by location and category.
- Plots sample locations using latitude and longitude.
- Calculates approximate distance from Karur using the Haversine formula.
- Exports charts, CSV summaries, and a text report to `outputs/`.

## Project structure
```text
Task4_Geospatial_Data_Analysis/
├── data/
│   └── locations.csv
├── outputs/
├── analyze_geospatial.py
├── requirements.txt
└── README.md
```

## Note
The data is synthetic and intended for demonstration only. The coordinate plot is a simple scatter visualization, not a detailed road or boundary map.
