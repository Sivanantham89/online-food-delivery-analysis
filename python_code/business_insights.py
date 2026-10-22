
import pandas as pd
from pathlib import Path

# Find project folder and load cleaned data
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "cleaned_food_delivery.csv"
)

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("ONLINE FOOD DELIVERY - BUSINESS INSIGHTS")
print("=" * 60)

# 1. Order status
print("\n1. ORDER STATUS")
print(df["order_status"].value_counts(dropna=False))

# 2. Orders by city
print("\n2. ORDERS BY CITY")
city_orders = df["city"].value_counts()
print(city_orders)

if not city_orders.empty:
    print(
        f"Highest order volume: {city_orders.idxmax()} "
        f"({city_orders.max():,} orders)"
    )

# 3. Orders by cuisine
print("\n3. ORDERS BY CUISINE")
cuisine_orders = df["cuisine_type"].value_counts()
print(cuisine_orders)

if not cuisine_orders.empty:
    print(
        f"Most ordered cuisine: {cuisine_orders.idxmax()} "
        f"({cuisine_orders.max():,} orders)"
    )

# 4. Cancellation reasons
print("\n4. CANCELLATION REASONS")
cancelled = df[df["order_status"] == "Cancelled"]
print(
    cancelled["cancellation_reason"]
    .fillna("Unknown")
    .replace("", "Unknown")
    .value_counts()
)

# 5. Cancellation rate by city
print("\n5. CANCELLATION RATE BY CITY")

city_status = (
    df.groupby("city")
    .agg(
        total_orders=("order_id", "count"),
        cancelled_orders=(
            "order_status",
            lambda values: (values == "Cancelled").sum()
        )
    )
)

city_status["cancellation_rate_pct"] = (
    city_status["cancelled_orders"]
    / city_status["total_orders"] * 100
)

print(
    city_status.sort_values(
        "cancellation_rate_pct", ascending=False
    ).round(2)
)

# 6. Revenue and average order value
print("\n6. REVENUE ANALYSIS")

df["final_amount"] = pd.to_numeric(
    df["final_amount"], errors="coerce"
)

delivered = df[df["order_status"] == "Delivered"]

valid_amounts = delivered.loc[
    delivered["final_amount"] >= 0, "final_amount"
].dropna()

print(f"Delivered orders: {len(delivered):,}")
print(f"Orders included in revenue: {len(valid_amounts):,}")
print(f"Provisional revenue: ₹{valid_amounts.sum():,.2f}")

if not valid_amounts.empty:
    print(
        f"Average order value: ₹{valid_amounts.mean():,.2f}"
    )

# 7. Delivery time by city
print("\n7. AVERAGE DELIVERY TIME BY CITY")

df["delivery_time_min"] = pd.to_numeric(
    df["delivery_time_min"], errors="coerce"
)

delivery_by_city = (
    delivered.groupby("city")["delivery_time_min"]
    .mean()
    .sort_values(ascending=False)
)

print(delivery_by_city.round(2))

# 8. Rating analysis
print("\n8. DELIVERY RATING ANALYSIS")

df["delivery_rating"] = pd.to_numeric(
    df["delivery_rating"], errors="coerce"
)

valid_ratings = delivered.loc[
    delivered["delivery_rating"].between(1, 5),
    "delivery_rating"
]

if not valid_ratings.empty:
    print(f"Average delivery rating: {valid_ratings.mean():.2f}/5")
else:
    print("No valid delivery ratings available.")

# 9. Data quality checks
print("\n9. DATA QUALITY CHECKS")

print(
    "Negative final amounts:",
    int((df["final_amount"] < 0).sum())
)

if "restaurant_rating" in df.columns:
    df["restaurant_rating"] = pd.to_numeric(
        df["restaurant_rating"], errors="coerce"
    )

    invalid_restaurant_ratings = (
        ~df["restaurant_rating"].between(1, 5)
    ) & df["restaurant_rating"].notna()

    print(
        "Restaurant ratings outside 1-5:",
        int(invalid_restaurant_ratings.sum())
    )

print("\nAnalysis completed.")
