
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"

sales = pd.read_csv(RAW_DIR / "sales.csv")
products = pd.read_csv(RAW_DIR / "products.csv")
stores = pd.read_csv(RAW_DIR / "stores.csv")
inventory = pd.read_csv(RAW_DIR / "inventory.csv")

print("=" * 65)
print("DATA VALIDATION")
print("=" * 65)

# 1. Date range
sales["Date"] = pd.to_datetime(sales["Date"])

print("\n[1] SALES DATE RANGE")
print("Start:", sales["Date"].min())
print("End  :", sales["Date"].max())

# 2. Unique primary keys
print("\n[2] PRIMARY KEY VALIDATION")

for name, df, key in [
    ("Products", products, "Product_ID"),
    ("Stores", stores, "Store_ID"),
    ("Sales", sales, "Sale_ID")
]:
    print(
        f"{name}:",
        "Unique =", df[key].is_unique,
        "| Null =", df[key].isnull().sum()
    )

# 3. Foreign key validation
print("\n[3] FOREIGN KEY VALIDATION")

invalid_store_sales = ~sales["Store_ID"].isin(stores["Store_ID"])
invalid_product_sales = ~sales["Product_ID"].isin(products["Product_ID"])

invalid_store_inventory = ~inventory["Store_ID"].isin(stores["Store_ID"])
invalid_product_inventory = ~inventory["Product_ID"].isin(products["Product_ID"])

print("Sales invalid Store_ID:", invalid_store_sales.sum())
print("Sales invalid Product_ID:", invalid_product_sales.sum())
print("Inventory invalid Store_ID:", invalid_store_inventory.sum())
print("Inventory invalid Product_ID:", invalid_product_inventory.sum())

# 4. Product price and cost conversion check
print("\n[4] PRODUCT PRICE VALIDATION")

for col in ["Product_Cost", "Product_Price"]:
    cleaned = (
        products[col]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.strip()
    )

    numeric = pd.to_numeric(cleaned, errors="coerce")

    print(f"\n{col}")
    print("Conversion failures:", numeric.isna().sum())
    print("Minimum:", numeric.min())
    print("Maximum:", numeric.max())

# 5. Inventory checks
print("\n[5] INVENTORY VALIDATION")

print("Negative stock:", (inventory["Stock_On_Hand"] < 0).sum())
print("Zero stock:", (inventory["Stock_On_Hand"] == 0).sum())

duplicate_keys = inventory.duplicated(
    subset=["Store_ID", "Product_ID"]
).sum()

print("Duplicate store-product combinations:", duplicate_keys)

# 6. Sales units
print("\n[6] SALES UNITS VALIDATION")

print("Minimum units:", sales["Units"].min())
print("Maximum units:", sales["Units"].max())
print("Zero or negative units:", (sales["Units"] <= 0).sum())

print("\n" + "=" * 65)
print("VALIDATION COMPLETED")
print("=" * 65)