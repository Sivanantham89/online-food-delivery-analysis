
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "cleaned_food_delivery.csv"
)

OUTPUT_DIR = PROJECT_DIR / "reports" / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

sns.set_theme(style="whitegrid")

# Convert order date
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

# Revenue analysis uses delivered orders only
delivered = df[df["order_status"] == "Delivered"].copy()

# 1. Orders by city
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="city", order=df["city"].value_counts().index)
plt.title("Total Orders by City")
plt.xlabel("City")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "orders_by_city.png")
plt.close()

# 2. Orders by cuisine
plt.figure(figsize=(9, 5))
sns.countplot(
    data=df, x="cuisine_type",
    order=df["cuisine_type"].value_counts().index
)
plt.title("Total Orders by Cuisine")
plt.xlabel("Cuisine")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "orders_by_cuisine.png")
plt.close()

# 3. Monthly revenue from delivered orders
monthly_revenue = (
    delivered.dropna(subset=["order_date"])
    .assign(month=lambda x: x["order_date"].dt.to_period("M").astype(str))
    .groupby("month")["final_amount"]
    .sum()
)

plt.figure(figsize=(12, 5))
monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue from Delivered Orders")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_revenue.png")
plt.close()

# 4. Delivery time distribution
plt.figure(figsize=(9, 5))
sns.histplot(
    data=delivered, x="delivery_time_min",
    bins=30, kde=True
)
plt.title("Delivery Time Distribution")
plt.xlabel("Delivery Time (minutes)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "delivery_time_distribution.png")
plt.close()

# 5. Order status
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="order_status")
plt.title("Delivered vs Cancelled Orders")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "order_status.png")
plt.close()

print("EDA charts created successfully!")
print("Charts saved in:", OUTPUT_DIR)
print("\nDelivered orders:", len(delivered))
print("Revenue from delivered orders:",
      round(delivered["final_amount"].sum(), 2))
