
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data" / "processed" / "cleaned_food_delivery.csv"

df = pd.read_csv(DATA_PATH)

print("=" * 55)
print("DATA QUALITY VALIDATION")
print("=" * 55)

# 1. Check order status and cancellation reasons
print("\n1. ORDER STATUS")
print(df["order_status"].value_counts(dropna=False))

print("\n2. STATUS vs CANCELLATION REASON")
print(pd.crosstab(
    df["order_status"],
    df["cancellation_reason"],
    dropna=False
))

# 2. Check ratings
print("\n3. INVALID RATINGS")
print("Delivery ratings outside 1-5:",
      ((df["delivery_rating"] < 1) |
       (df["delivery_rating"] > 5)).sum())

print("Restaurant ratings outside 1-5:",
      ((df["restaurant_rating"] < 1) |
       (df["restaurant_rating"] > 5)).sum())

# 3. Check financial values
print("\n4. NEGATIVE FINANCIAL VALUES")
for col in ["order_value", "discount_applied",
            "final_amount", "profit_margin"]:
    print(f"{col}: {(df[col] < 0).sum()}")

# 4. Inspect customer age distribution
print("\n5. CUSTOMER AGE FREQUENCIES")
print(df["customer_age"].value_counts().sort_index().to_string())

# 5. Parse dates and inspect busiest dates
dates = pd.to_datetime(df["order_date"], errors="coerce")

print("\n6. INVALID DATES:", dates.isna().sum())
print("\nORDERS PER DATE — TOP 10")
print(dates.value_counts().head(10).to_string())

# 6. Check order time
print("\n7. ORDER TIME DISTRIBUTION")
print(df["order_time"].value_counts().head(20).to_string())

# 7. Check duplicate order IDs
print("\n8. DUPLICATE ORDER IDS:",
      df["order_id"].duplicated().sum())

print("\nValidation completed.")
