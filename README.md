# Retail Sales & Inventory Analysis

End-to-end retail sales and inventory analysis using Python, SQL, and Power BI.

## Project Overview

This project analyzes retail sales performance and inventory data from January 2022 to September 2023. The goal is to identify sales trends, evaluate product and store performance, and provide insights into inventory conditions through data analysis and interactive visualization.

## Tools & Technologies

- **Python** — Data profiling, validation, cleaning, and exploratory data analysis.
- **Pandas** — Data manipulation and preprocessing.
- **SQLite** — Data storage and SQL-based analysis.
- **SQL** — Sales, product, store, and inventory analysis.
- **Power BI** — Interactive dashboard development.
- **DAX** — KPI calculations and business metrics.

## Project Workflow

1. **Data Profiling & Validation** — Examined dataset structure, missing values, duplicates, and data consistency.
2. **Data Cleaning & Preprocessing** — Cleaned and prepared sales, products, stores, and inventory datasets using Python.
3. **Database Loading** — Loaded processed datasets into SQLite.
4. **SQL Analysis** — Analyzed overall performance, monthly trends, top products, category performance, store city performance, and inventory.
5. **Exploratory Data Analysis** — Explored patterns and generated visualizations using Python.
6. **Power BI Dashboard** — Developed an interactive dashboard with KPI cards and sales performance visualizations.

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Total Revenue | $14,444,572.35 |
| Estimated Profit | $4,014,029.00 |
| Total Units Sold | 1,090,565 |
| Profit Margin | 27.79% |

## Key Findings

- Total estimated revenue reached approximately $14.44 million.
- Toys generated the highest revenue among product categories.
- Lego Bricks was the top revenue-generating product.
- March 2023 recorded the highest monthly revenue.
- 77 inventory records had zero stock out of 1,593 records.

## Repository Structure

```text
retail-sales-inventory-analysis/
├── reports/
│   └── figures/
├── scripts/
│   ├── profile_data.py
│   ├── validate_data.py
│   ├── clean_data.py
│   ├── load_to_sqlite.py
│   ├── run_sql_analysis.py
│   └── eda.py
├── sql/
│   └── analysis.sql
├── .gitignore
└── requirements.txt
```

## Visualizations

Python EDA visualizations are available in `reports/figures/`.

## Notes & Limitations

Revenue and estimated profit are calculated using units sold, product prices, and product costs provided in the dataset. These figures represent analytical estimates, not actual accounting or financial statements.

The raw and processed datasets and local SQLite database are excluded from this repository. Refer to the original dataset source for the data files.

## Author

**Choininda**

GitHub: [@choininda-lgtm](https://github.com/choininda-lgtm)
