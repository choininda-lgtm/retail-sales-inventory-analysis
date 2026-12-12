
from pathlib import Path
import pandas as pd
import sqlite3

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "data" / "retail_sales.db"

datasets = {
    "sales": "sales_clean.csv",
    "products": "products_clean.csv",
    "stores": "stores_clean.csv",
    "inventory": "inventory_clean.csv"
}

print("=" * 60)
print("LOADING DATA INTO SQLITE")
print("=" * 60)

with sqlite3.connect(DB_PATH) as conn:

    for table_name, filename in datasets.items():

        file_path = PROCESSED_DIR / filename
        df = pd.read_csv(file_path)

        if table_name == "sales":
            df["Date"] = pd.to_datetime(df["Date"])

        elif table_name == "stores":
            df["Store_Open_Date"] = pd.to_datetime(
                df["Store_Open_Date"]
            )

        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"{table_name}: {len(df):,} records loaded")

    print("\n--- DATABASE VERIFICATION ---")

    for table_name in datasets:

        result = pd.read_sql_query(
            f"SELECT COUNT(*) AS total FROM {table_name}",
            conn
        )

        print(
            f"{table_name}: "
            f"{result.iloc[0]['total']:,} records"
        )

print("\nDATABASE LOADING COMPLETED!")
print("Database:", DB_PATH)