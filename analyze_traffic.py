import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "web_traffic.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["date"] = pd.to_datetime(df["date"])

# Basic data validation
df = df.drop_duplicates()
numeric_cols = [
    "sessions", "page_views", "bounce_rate",
    "avg_session_duration_seconds", "conversions"
]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=numeric_cols)
df = df[(df["sessions"] >= 0) & (df["page_views"] >= 0)]
df = df[(df["bounce_rate"] >= 0) & (df["bounce_rate"] <= 100)]

# Key metrics
total_sessions = int(df["sessions"].sum())
total_page_views = int(df["page_views"].sum())
total_conversions = int(df["conversions"].sum())
overall_bounce = (df["bounce_rate"] * df["sessions"]).sum() / total_sessions
conversion_rate = total_conversions / total_sessions * 100
pages_per_session = total_page_views / total_sessions

source_summary = df.groupby("source").agg(
    sessions=("sessions", "sum"),
    conversions=("conversions", "sum")
).sort_values("sessions", ascending=False)
device_summary = df.groupby("device")["sessions"].sum().sort_values(ascending=False)

# Chart 1: sessions by traffic source
source_summary["sessions"].plot(kind="bar", title="Sessions by Traffic Source")
plt.xlabel("Traffic Source")
plt.ylabel("Sessions")
plt.tight_layout()
plt.savefig(OUT / "sessions_by_source.png")
plt.close()

# Chart 2: sessions by device
device_summary.plot(kind="pie", autopct="%1.1f%%", title="Sessions by Device")
plt.ylabel("")
plt.tight_layout()
plt.savefig(OUT / "sessions_by_device.png")
plt.close()

# Chart 3: daily sessions
daily = df.groupby("date")["sessions"].sum()
daily.plot(kind="line", marker="o", title="Daily Website Sessions")
plt.xlabel("Date")
plt.ylabel("Sessions")
plt.tight_layout()
plt.savefig(OUT / "daily_sessions.png")
plt.close()

source_summary.to_csv(OUT / "source_summary.csv")
df.to_csv(OUT / "cleaned_web_traffic.csv", index=False)

report = f"""WEB TRAFFIC ANALYTICS REPORT
============================
Dataset rows analyzed: {len(df)}
Total sessions: {total_sessions}
Total page views: {total_page_views}
Total conversions: {total_conversions}
Weighted average bounce rate: {overall_bounce:.2f}%
Conversion rate: {conversion_rate:.2f}%
Pages per session: {pages_per_session:.2f}

Sessions by source:
{source_summary.to_string()}

Sessions by device:
{device_summary.to_string()}

Note: This is a small synthetic sample dataset created for learning and demonstration.
"""
(OUT / "traffic_report.txt").write_text(report, encoding="utf-8")
print(report)
print("Charts and output files saved in the outputs folder.")
