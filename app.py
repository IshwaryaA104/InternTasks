import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Sales Analytics Dashboard", page_icon="📊", layout="wide")

DATA_PATH = Path(__file__).resolve().parent / "data" / "sales_data.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    for col in ["sales", "orders", "customers"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["date", "sales", "orders", "customers"])
    df = df[(df["sales"] >= 0) & (df["orders"] >= 0) & (df["customers"] >= 0)]
    return df

df = load_data()

st.title("Sales Analytics Dashboard")
st.caption("Interactive dashboard built with Python, Streamlit, Pandas and Plotly.")

st.sidebar.header("Dashboard Filters")
regions = st.sidebar.multiselect("Select region", sorted(df["region"].unique()), default=sorted(df["region"].unique()))
products = st.sidebar.multiselect("Select product", sorted(df["product"].unique()), default=sorted(df["product"].unique()))
channels = st.sidebar.multiselect("Select sales channel", sorted(df["channel"].unique()), default=sorted(df["channel"].unique()))

filtered = df[
    df["region"].isin(regions)
    & df["product"].isin(products)
    & df["channel"].isin(channels)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters. Please change the filters.")
    st.stop()

total_sales = filtered["sales"].sum()
total_orders = int(filtered["orders"].sum())
total_customers = int(filtered["customers"].sum())
average_order_value = total_sales / total_orders if total_orders else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"₹{total_sales:,.0f}")
c2.metric("Total Orders", f"{total_orders:,}")
c3.metric("Total Customers", f"{total_customers:,}")
c4.metric("Average Order Value", f"₹{average_order_value:,.0f}")

left, right = st.columns(2)
with left:
    sales_region = filtered.groupby("region", as_index=False)["sales"].sum()
    fig_region = px.bar(sales_region, x="region", y="sales", color="region",
                        title="Sales by Region", labels={"sales": "Sales (₹)", "region": "Region"})
    st.plotly_chart(fig_region, use_container_width=True)

with right:
    sales_product = filtered.groupby("product", as_index=False)["sales"].sum()
    fig_product = px.pie(sales_product, names="product", values="sales", hole=0.35,
                         title="Sales Share by Product")
    st.plotly_chart(fig_product, use_container_width=True)

daily = filtered.groupby("date", as_index=False)["sales"].sum()
fig_daily = px.line(daily, x="date", y="sales", markers=True,
                    title="Daily Sales Trend", labels={"sales": "Sales (₹)", "date": "Date"})
st.plotly_chart(fig_daily, use_container_width=True)

st.subheader("Filtered Sales Records")
st.dataframe(filtered.sort_values("date", ascending=False), use_container_width=True)

csv_download = filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download filtered data as CSV", data=csv_download,
                   file_name="filtered_sales_data.csv", mime="text/csv")

st.caption("Learning project: the included sales records are synthetic sample data, not real business transactions.")
