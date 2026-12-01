"""Interactive Streamlit dashboard for the sales analysis project."""
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "processed" / "sales_data_clean.csv"

st.set_page_config(page_title="Sales Insights Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Insights Dashboard")
st.caption("Explore revenue, profit, products, regions and monthly sales.")

@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE, parse_dates=["Order_Date"])

try:
    df = load_data()
except FileNotFoundError:
    st.error("Cleaned dataset not found. Run `python src/clean_data.py` first.")
    st.stop()

st.sidebar.header("Filter data")
regions = st.sidebar.multiselect("Region", sorted(df["Region"].dropna().unique()), default=sorted(df["Region"].dropna().unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].dropna().unique()), default=sorted(df["Category"].dropna().unique()))
channels = st.sidebar.multiselect("Sales channel", sorted(df["Sales_Channel"].dropna().unique()), default=sorted(df["Sales_Channel"].dropna().unique()))
filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories) & df["Sales_Channel"].isin(channels)]

if filtered.empty:
    st.warning("No rows match these filters. Select at least one option in each filter.")
    st.stop()

revenue = filtered["Revenue"].sum()
profit = filtered["Profit"].sum()
orders = filtered["Order_ID"].nunique()
avg_order = filtered.groupby("Order_ID")["Revenue"].sum().mean()

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total revenue", f"${revenue:,.0f}")
m2.metric("Total profit", f"${profit:,.0f}")
m3.metric("Unique orders", f"{orders:,}")
m4.metric("Average order value", f"${avg_order:,.2f}")

left, right = st.columns(2)
with left:
    by_month = filtered.groupby("Order_Month", as_index=False)["Revenue"].sum()
    fig = px.line(by_month, x="Order_Month", y="Revenue", markers=True, title="Monthly revenue trend")
    st.plotly_chart(fig, use_container_width=True)
with right:
    by_category = filtered.groupby("Category", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False)
    fig = px.bar(by_category, x="Category", y="Revenue", title="Revenue by category", text_auto=".2s")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    by_region = filtered.groupby("Region", as_index=False)["Revenue"].sum().sort_values("Revenue", ascending=False)
    fig = px.bar(by_region, x="Region", y="Revenue", title="Revenue by region", text_auto=".2s")
    st.plotly_chart(fig, use_container_width=True)
with right:
    by_channel = filtered.groupby("Sales_Channel", as_index=False)["Profit"].sum()
    fig = px.pie(by_channel, names="Sales_Channel", values="Profit", title="Profit share by sales channel", hole=.45)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Product performance")
product_table = filtered.groupby("Product", as_index=False).agg(
    Quantity_Sold=("Quantity", "sum"), Revenue=("Revenue", "sum"), Profit=("Profit", "sum")
).sort_values("Revenue", ascending=False)
st.dataframe(product_table, use_container_width=True, hide_index=True)

st.download_button(
    "Download filtered data as CSV",
    filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)
st.caption("Dataset is synthetic and created for educational practice; it does not represent a real company.")
