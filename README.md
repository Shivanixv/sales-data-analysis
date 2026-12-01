# Sales Data Analysis & Interactive Dashboard

A beginner-friendly portfolio project that demonstrates a complete data-analysis workflow using Python, Pandas, SQL and Streamlit.

> **Dataset disclosure:** The included sales dataset is synthetic and was generated for educational practice. It does not represent a real company or real customer transactions.

## Project goals
Explore sales performance and answer questions such as:
- How much revenue and profit were generated?
- Which regions and product categories perform best?
- How does revenue change month by month?
- Which sales channels contribute most to profit?
- Which products generate the most revenue?
- How do discount levels relate to average revenue and profit?

## Key results from the included dataset
- Total revenue: **$428,660.13**
- Total profit: **$103,709.09**
- Unique orders: **500**
- Average revenue per order: **$857.32**
- Highest-revenue region: **Central**
- Highest-revenue category: **Technology**

See [`reports/initial_findings.md`](reports/initial_findings.md) for detailed tables and observations.

## Tools and technologies
- Python
- Pandas and NumPy
- SQL
- Streamlit
- Plotly
- Git and GitHub

## Project structure
```text
Sales-Data-Analysis/
├── app.py
├── requirements.txt
├── data/
│   ├── raw/sales_data.csv
│   └── processed/sales_data_clean.csv
├── src/
│   ├── clean_data.py
│   └── analysis.py
├── sql/
│   └── analysis_queries.sql
└── reports/
    ├── initial_findings.md
    ├── sales_by_region.csv
    ├── sales_by_category.csv
    ├── sales_by_channel.csv
    └── monthly_sales.csv
```

## Run the project locally
1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. (Recommended) Create and activate a virtual environment.
5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
6. Clean the raw dataset:
   ```bash
   python src/clean_data.py
   ```
7. Generate summary tables:
   ```bash
   python src/analysis.py
   ```
8. Launch the interactive dashboard:
   ```bash
   streamlit run app.py
   ```

## Data cleaning performed
- Parsed the order date into a date type.
- Removed duplicate rows.
- Filled missing region, customer segment and sales channel values with `Unknown`.
- Converted numeric fields to numeric data types.
- Removed rows missing essential date or financial values.
- Added month and year columns for trend analysis.

## SQL analysis
See [`sql/analysis_queries.sql`](sql/analysis_queries.sql) for queries covering KPIs, region and category performance, monthly trends, sales channels, top products and discount bands.

## Limitations
- Synthetic data is useful for practising the workflow but cannot support claims about actual market or company performance.
- Profit values are supplied as part of the practice dataset; this project does not independently validate the business's cost-accounting model.
- Correlation or group differences should not automatically be interpreted as causal effects.

## Author
Add your name and profile links here before publishing.
