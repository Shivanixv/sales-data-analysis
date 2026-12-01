"""Clean the raw sales CSV and save a processed version."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "sales_data.csv"
OUTPUT_FILE = ROOT / "data" / "processed" / "sales_data_clean.csv"

def clean_sales_data(data: pd.DataFrame) -> pd.DataFrame:
    data = data.copy()
    data["Order_Date"] = pd.to_datetime(data["Order_Date"], errors="coerce")
    before = len(data)
    data = data.drop_duplicates()
    removed_duplicates = before - len(data)

    for column in ["Region", "Customer_Segment", "Sales_Channel"]:
        data[column] = data[column].fillna("Unknown")

    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce").fillna(0).astype(int)
    for column in ["Unit_Price", "Discount", "Revenue", "Profit"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.dropna(subset=["Order_Date", "Unit_Price", "Revenue", "Profit"])
    data["Order_Month"] = data["Order_Date"].dt.to_period("M").astype(str)
    data["Order_Year"] = data["Order_Date"].dt.year
    print(f"Removed duplicate rows: {removed_duplicates}")
    print(f"Rows remaining after cleaning: {len(data)}")
    return data

if __name__ == "__main__":
    sales = pd.read_csv(RAW_FILE)
    cleaned = clean_sales_data(sales)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved cleaned data to: {OUTPUT_FILE}")
