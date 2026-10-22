
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "cleaned_food_delivery.csv"
)

OUTPUT_DIR = PROJECT_DIR / "reports"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Separate delivered and cancelled orders
delivered = df[df["order_status"] == "Delivered"].copy()
cancelled = df[df["order_status"] == "Cancelled"].copy()

# 1. Overall KPIs
total_orders = len(df)
total_delivered = len(delivered)
total_cancelled = len(cancelled)

# Revenue is calculated from delivered orders only.
# Negative amounts are flagged for further investigation.
valid_revenue = delivered.loc[
    delivered["final_amount"] >= 0, "final_amount"
]

total_revenue = valid_revenue.sum()
average_order_value = valid_revenue.mean()

cancellation_rate = (
    total_cancelled / total_orders * 100
    if total_orders else 0
)

average_delivery_time = delivered["delivery_time_min"].mean()

valid_delivery_ratings = delivered.loc[
    delivered["delivery_rating"].between(1, 5),
    "delivery_rating"
]
average_delivery_rating = valid_delivery_ratings.mean()

average_profit_margin = delivered["profit_margin"].mean() * 100

print("=" * 50)
print("ONLINE FOOD DELIVERY - BUSINESS KPIs")
print("=" * 50)

print(f"Total Orders: {total_orders:,}")
print(f"Delivered Orders: {total_delivered:,}")
print(f"Cancelled Orders: {total_cancelled:,}")
print(f"Revenue (non-negative delivered amounts): {total_revenue:,.2f}")
print(f"Average Order Value: {average_order_value:,.2f}")
print(f"Cancellation Rate: {cancellation_rate:.2f}%")
print(f"Average Delivery Time: {average_delivery_time:.2f} minutes")
print(f"Average Delivery Rating: {average_delivery_rating:.2f}/5")
print(f"Average Profit Margin: {average_profit_margin:.2f}%")

# 2. Orders by city
print("\nORDERS BY CITY")
print(df.groupby("city").size().sort_values(ascending=False))

# 3. Revenue by cuisine
print("\nREVENUE BY CUISINE")
print(
    delivered.groupby("cuisine_type")["final_amount"]
    .sum().sort_values(ascending=False).round(2)
)

# 4. Top 10 customers by delivered spending
print("\nTOP 10 CUSTOMERS BY SPENDING")
print(
    delivered.groupby("customer_id")["final_amount"]
    .sum().sort_values(ascending=False).head(10).round(2)
)

# 5. Payment preferences
print("\nPAYMENT MODE COUNTS")
print(df["payment_mode"].value_counts())

# 6. Cancellation reasons among cancelled orders
print("\nCANCELLATION REASONS")
print(cancelled["cancellation_reason"].value_counts())

# 7. Save KPI results
kpis = pd.DataFrame({
    "metric": [
        "Total Orders",
        "Delivered Orders",
        "Cancelled Orders",
        "Revenue (non-negative delivered amounts)",
        "Average Order Value",
        "Cancellation Rate (%)",
        "Average Delivery Time (minutes)",
        "Average Delivery Rating",
        "Average Profit Margin (%)"
    ],
    "value": [
        total_orders,
        total_delivered,
        total_cancelled,
        total_revenue,
        average_order_value,
        cancellation_rate,
        average_delivery_time,
        average_delivery_rating,
        average_profit_margin
    ]
})

kpis.to_csv(OUTPUT_DIR / "business_kpis.csv", index=False)

print("\nKPI report saved to reports/business_kpis.csv")
