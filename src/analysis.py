"""Generate summary tables for the sales analysis project."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "processed" / "sales_data_clean.csv"
REPORT_DIR = ROOT / "reports"

def main():
    df = pd.read_csv(DATA_FILE, parse_dates=["Order_Date"])
    REPORT_DIR.mkdir(exist_ok=True)

    summaries = {
        "sales_by_region.csv": df.groupby("Region", as_index=False).agg(
            Orders=("Order_ID", "nunique"), Revenue=("Revenue", "sum"), Profit=("Profit", "sum")
        ).sort_values("Revenue", ascending=False),
        "sales_by_category.csv": df.groupby("Category", as_index=False).agg(
            Orders=("Order_ID", "nunique"), Revenue=("Revenue", "sum"), Profit=("Profit", "sum")
        ).sort_values("Revenue", ascending=False),
        "sales_by_channel.csv": df.groupby("Sales_Channel", as_index=False).agg(
            Orders=("Order_ID", "nunique"), Revenue=("Revenue", "sum"), Profit=("Profit", "sum")
        ).sort_values("Revenue", ascending=False),
        "monthly_sales.csv": df.groupby("Order_Month", as_index=False).agg(
            Revenue=("Revenue", "sum"), Profit=("Profit", "sum")
        ).sort_values("Order_Month")
    }
    for filename, table in summaries.items():
        table.to_csv(REPORT_DIR / filename, index=False)
        print(f"Created {filename}")

    print("\\nKEY METRICS")
    print(f"Unique orders: {df['Order_ID'].nunique():,}")
    print(f"Revenue: {df['Revenue'].sum():,.2f}")
    print(f"Profit: {df['Profit'].sum():,.2f}")
    print(f"Average revenue per order: {df.groupby('Order_ID')['Revenue'].sum().mean():,.2f}")

if __name__ == "__main__":
    main()
