
from pathlib import Path
import pandas as pd

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"

FILES = [
    "sales.csv",
    "products.csv",
    "stores.csv",
    "inventory.csv"
]

def profile_dataset(filename):
    file_path = RAW_DIR / filename

    print("\n" + "=" * 70)
    print(f"DATASET: {filename}")
    print("=" * 70)

    df = pd.read_csv(file_path)

    print(f"\nJumlah baris   : {df.shape[0]:,}")
    print(f"Jumlah kolom   : {df.shape[1]}")

    print("\n--- COLUMN INFORMATION ---")
    print(df.dtypes.to_string())

    print("\n--- MISSING VALUES ---")
    missing = df.isnull().sum()
    print(missing.to_string())

    print("\n--- DUPLICATE ROWS ---")
    print(f"Duplicates: {df.duplicated().sum():,}")

    print("\n--- SAMPLE DATA ---")
    print(df.head(5).to_string(index=False))

    print("\n--- MEMORY USAGE ---")
    print(f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

    return df


if __name__ == "__main__":
    for filename in FILES:
        profile_dataset(filename)

    print("\n" + "=" * 70)
    print("DATA PROFILING COMPLETED!")
    print("=" * 70)