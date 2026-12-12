
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "reports" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned datasets
sales = pd.read_csv(DATA_DIR / "sales_clean.csv", parse_dates=["Date"])
products = pd.read_csv(DATA_DIR / "products_clean.csv")
stores = pd.read_csv(DATA_DIR / "stores_clean.csv")

# Join datasets
df = sales.merge(products, on="Product_ID", how="inner")
df = df.merge(stores, on="Store_ID", how="inner")

# Calculate estimated revenue and profit
df["Revenue"] = df["Units"] * df["Product_Price"]
df["Estimated_Profit"] = (
    df["Units"] * (df["Product_Price"] - df["Product_Cost"])
)

print("=" * 65)
print("RETAIL SALES & INVENTORY - EXPLORATORY DATA ANALYSIS")
print("=" * 65)

print("\nDataset Overview")
print(f"Total transactions : {len(df):,}")
print(f"Total units sold   : {df['Units'].sum():,}")
print(f"Total revenue      : ${df['Revenue'].sum():,.2f}")
print(f"Estimated profit   : ${df['Estimated_Profit'].sum():,.2f}")

# 1. Monthly Revenue Trend
monthly = (
    df.groupby(df["Date"].dt.to_period("M"))["Revenue"]
    .sum()
)

plt.figure(figsize=(12, 6))
monthly.index = monthly.index.astype(str)
monthly.plot(marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Estimated Revenue ($)")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_revenue.png", dpi=300)
plt.close()

# 2. Revenue by Product Category
category = (
    df.groupby("Product_Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
category.plot(kind="bar")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Estimated Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "category_revenue.png", dpi=300)
plt.close()

# 3. Top 10 Products by Revenue
top_products = (
    df.groupby("Product_Name")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
top_products.plot(kind="barh")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Estimated Revenue ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_products.png", dpi=300)
plt.close()

# 4. Revenue by City
city = (
    df.groupby("Store_City")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))
city.plot(kind="barh")
plt.title("Top 10 Cities by Revenue")
plt.xlabel("Estimated Revenue ($)")
plt.ylabel("City")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_cities.png", dpi=300)
plt.close()

print("\nEDA charts saved successfully:")
for file in sorted(OUTPUT_DIR.glob("*.png")):
    print(f"- {file.name}")

print("\nEDA COMPLETED!")