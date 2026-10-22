
import pandas as pd
from pathlib import Path

# Locate the project and cleaned dataset
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data" / "processed" / "cleaned_food_delivery.csv"

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {DATA_PATH}"
    )

df = pd.read_csv(DATA_PATH)

print("=" * 50)
print("ONLINE FOOD DELIVERY ANALYSIS - EDA")
print("=" * 50)

# 1. Dataset overview
print("\n1. DATASET OVERVIEW")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Column names and data types
print("\n2. COLUMN NAMES AND DATA TYPES")
print(df.dtypes.to_string())

# 3. Numerical summary
print("\n3. NUMERICAL SUMMARY")
print(df.describe().round(2).to_string())

# 4. Categorical summary
print("\n4. CATEGORICAL COLUMN SUMMARY")

categorical_cols = df.select_dtypes(
    include=["object", "string", "category"]
).columns

for col in categorical_cols:
    print(f"\n{col}")
    print("Unique values:", df[col].nunique())
    print(df[col].value_counts().head(10).to_string())

# 5. Missing values
print("\n5. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0].to_string()
      if missing.any() else "No missing values found.")

print("\nEDA inspection completed!")
