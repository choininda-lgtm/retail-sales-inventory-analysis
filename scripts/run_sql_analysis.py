
from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "data" / "retail_sales.db"
SQL_PATH = BASE_DIR / "sql" / "analysis.sql"

sql_content = SQL_PATH.read_text(encoding="utf-8")

queries = [
    statement.strip()
    for statement in sql_content.split(";")
    if statement.strip()
]

print("=" * 70)
print("RETAIL SALES & INVENTORY - SQL ANALYSIS")
print("=" * 70)

with sqlite3.connect(DB_PATH) as conn:
    for index, query in enumerate(queries, start=1):
        print(f"\n{'=' * 70}")
        print(f"QUERY RESULT {index}")
        print("=" * 70)

        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))

print("\n" + "=" * 70)
print("SQL ANALYSIS COMPLETED!")
print("=" * 70)