
import pandas as pd
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "cleaned_food_delivery.csv"
)

# If your project has the scripts folder structure instead,
# adjust DATA_PATH to match your actual project folders.
df = pd.read_csv(DATA_PATH)

print("\n1. RESTAURANT RATINGS ABOVE 5")
print(
    df.loc[df["restaurant_rating"] > 5,
           ["order_id", "restaurant_name", "restaurant_rating"]]
    .head(10).to_string(index=False)
)

print("\n2. ORDERS WITH NEGATIVE FINAL AMOUNT")
print(
    df.loc[df["final_amount"] < 0,
           ["order_id", "order_value", "discount_applied",
            "final_amount", "order_status"]]
    .head(10).to_string(index=False)
)

print("\n3. CUSTOMER AGE 39")
print("Total records:", (df["customer_age"] == 39).sum())
print(
    df.loc[df["customer_age"] == 39,
           ["customer_id", "customer_age"]]
    .head(10).to_string(index=False)
)

print("\n4. JULY 15, 2024 ORDERS")
dates = pd.to_datetime(df["order_date"], errors="coerce")
print(
    df.loc[dates == pd.Timestamp("2024-07-15"),
           ["order_id", "order_date", "order_status",
            "order_value", "final_amount"]]
    .head(10).to_string(index=False)
)

print("\n5. CANCELLATION REASONS BY STATUS")
print(pd.crosstab(df["order_status"], df["cancellation_reason"]))

print("\nInvestigation completed. No data was modified.")
