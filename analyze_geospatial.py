import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "locations.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df = df.drop_duplicates()
for col in ["latitude", "longitude", "visits"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["latitude", "longitude", "visits"])
df = df[
    df["latitude"].between(-90, 90)
    & df["longitude"].between(-180, 180)
    & (df["visits"] >= 0)
]

# Summarize visits by location and category
location_summary = df.groupby("location")["visits"].sum().sort_values(ascending=False)
category_summary = df.groupby("category")["visits"].sum().sort_values(ascending=False)

# Calculate distance from Karur using the Haversine formula
def haversine_km(lat1, lon1, lat2, lon2):
    radius = 6371
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlon / 2) ** 2
    return 2 * radius * math.asin(math.sqrt(a))

center_lat, center_lon = 10.9601, 78.0766
df["distance_from_karur_km"] = df.apply(
    lambda row: haversine_km(center_lat, center_lon, row["latitude"], row["longitude"]),
    axis=1
)

# Plot locations on a latitude-longitude scatter map
plt.figure()
sizes = df["visits"] * 2
plt.scatter(df["longitude"], df["latitude"], s=sizes, alpha=0.6)
for _, row in df.iterrows():
    plt.annotate(row["location"], (row["longitude"], row["latitude"]), fontsize=7)
plt.title("Geographical Distribution of Sample Locations")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.tight_layout()
plt.savefig(OUT / "location_distribution.png")
plt.close()

location_summary.plot(kind="bar", title="Total Visits by Location")
plt.xlabel("Location")
plt.ylabel("Visits")
plt.tight_layout()
plt.savefig(OUT / "visits_by_location.png")
plt.close()

category_summary.to_csv(OUT / "visits_by_category.csv")
location_summary.to_csv(OUT / "visits_by_location.csv")
df.to_csv(OUT / "analyzed_locations.csv", index=False)

report = f"""GEOSPATIAL DATA ANALYSIS REPORT
================================
Valid records analyzed: {len(df)}
Number of locations: {df['location'].nunique()}
Total visits: {int(df['visits'].sum())}

Visits by location:
{location_summary.to_string()}

Visits by category:
{category_summary.to_string()}

Distance from Karur:
{df.groupby('location')['distance_from_karur_km'].min().sort_values().round(2).to_string()}

Note: The dataset is synthetic and is intended only for learning and demonstration.
The scatter plot uses latitude and longitude coordinates; it is not a street-level map.
"""
(OUT / "geospatial_report.txt").write_text(report, encoding="utf-8")
print(report)
print("Charts and analysis files saved in the outputs folder.")
