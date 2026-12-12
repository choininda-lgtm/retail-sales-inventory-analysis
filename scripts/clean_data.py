
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def load_data(filename):
    return pd.read_csv(RAW_DIR / filename)


# 1. Clean Sales
print("\n[1] Cleaning Sales...")

sales = load_data("sales.csv")

sales["Date"] = pd.to_datetime(
    sales["Date"],
    errors="raise"
)

sales["Units"] = sales["Units"].astype("int64")

sales.to_csv(
    PROCESSED_DIR / "sales_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Sales cleaned:", sales.shape)


# 2. Clean Products
print("\n[2] Cleaning Products...")

products = load_data("products.csv")

# Remove unnecessary spaces from text columns
text_columns = ["Product_Name", "Product_Category"]

for col in text_columns:
    products[col] = products[col].str.strip()

# Convert currency strings into numeric values
for col in ["Product_Cost", "Product_Price"]:
    products[col] = pd.to_numeric(
        products[col]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip(),
        errors="raise"
    )

products.to_csv(
    PROCESSED_DIR / "products_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Products cleaned:", products.shape)


# 3. Clean Stores
print("\n[3] Cleaning Stores...")

stores = load_data("stores.csv")

for col in ["Store_Name", "Store_City", "Store_Location"]:
    stores[col] = stores[col].str.strip()

stores["Store_Open_Date"] = pd.to_datetime(
    stores["Store_Open_Date"],
    errors="raise"
)

stores.to_csv(
    PROCESSED_DIR / "stores_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Stores cleaned:", stores.shape)


# 4. Clean Inventory
print("\n[4] Cleaning Inventory...")

inventory = load_data("inventory.csv")

inventory["Stock_On_Hand"] = inventory[
    "Stock_On_Hand"
].astype("int64")

inventory.to_csv(
    PROCESSED_DIR / "inventory_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Inventory cleaned:", inventory.shape)


# 5. Final verification
print("\n[5] Final Verification")

datasets = {
    "sales": sales,
    "products": products,
    "stores": stores,
    "inventory": inventory
}

for name, df in datasets.items():
    print(f"\n{name.upper()}")
    print("Rows:", len(df))
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED!")
print("=" * 60)
print("Output directory:", PROCESSED_DIR)