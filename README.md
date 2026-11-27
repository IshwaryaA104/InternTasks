# Task 5 - Interactive Dashboard Development

## Objective
Build an interactive sales dashboard that helps users explore business performance using key metrics, filters, charts, and a data table.

## Tools
- Python
- Streamlit
- Pandas
- Plotly

## Features
- KPI cards for total sales, total orders, total customers, and average order value.
- Interactive filters for region, product, and sales channel.
- Bar chart showing sales by region.
- Donut chart showing sales share by product.
- Line chart showing daily sales trend.
- Filtered data table and CSV download button.
- Basic data cleaning and validation.

## Project structure
```text
Task5_Interactive_Dashboard_Development/
├── data/
│   └── sales_data.csv
├── app.py
├── requirements.txt
└── README.md
```

## Run locally
1. Install Python.
2. Open a terminal in this project folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Start the dashboard:
   `streamlit run app.py`
5. Open the local URL shown in the terminal.

## Dataset
`data/sales_data.csv` contains synthetic sample sales records created for this learning project. It does not contain real customer or business data.
