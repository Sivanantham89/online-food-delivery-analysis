
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================
st.set_page_config(
    page_title="Online Food Delivery Analysis",
    page_icon="🍔",
    layout="wide"
)

# ==================================================
# 2. LOAD DATA
# ==================================================
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "cleaned_food_delivery.csv"
)

st.title("🍔 Online Food Delivery Analysis")
st.caption("Data-driven business insights")

if not DATA_PATH.exists():
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()


@st.cache_data
def load_data(path):
    data = pd.read_csv(path)

    data["order_date"] = pd.to_datetime(
        data["order_date"], errors="coerce"
    )

    numeric_columns = [
        "final_amount",
        "order_value",
        "delivery_time_min",
        "delivery_rating",
        "restaurant_rating",
        "profit_margin",
        "distance_km"
    ]

    for column in numeric_columns:
        if column in data.columns:
            data[column] = pd.to_numeric(
                data[column], errors="coerce"
            )

    return data


df = load_data(str(DATA_PATH))

if df.empty:
    st.warning("The dataset contains no records.")
    st.stop()

# ==================================================
# 3. SIDEBAR FILTERS
# ==================================================
st.sidebar.header("🔎 Filter Orders")

cities = ["All"] + sorted(
    df["city"].dropna().unique().tolist()
)
cuisines = ["All"] + sorted(
    df["cuisine_type"].dropna().unique().tolist()
)
statuses = ["All"] + sorted(
    df["order_status"].dropna().unique().tolist()
)

selected_city = st.sidebar.selectbox("City", cities)
selected_cuisine = st.sidebar.selectbox(
    "Cuisine", cuisines
)
selected_status = st.sidebar.selectbox(
    "Order Status", statuses
)

valid_dates = df["order_date"].dropna()
start_date = None
end_date = None

if not valid_dates.empty:
    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()

    date_range = st.sidebar.date_input(
        "Order Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, (tuple, list)):
        if len(date_range) == 2:
            start_date, end_date = date_range

# Apply filters
filtered = df.copy()

if selected_city != "All":
    filtered = filtered[
        filtered["city"] == selected_city
    ]

if selected_cuisine != "All":
    filtered = filtered[
        filtered["cuisine_type"] == selected_cuisine
    ]

if selected_status != "All":
    filtered = filtered[
        filtered["order_status"] == selected_status
    ]

if start_date is not None and end_date is not None:
    filtered = filtered[
        filtered["order_date"].dt.date.between(
            start_date, end_date
        )
    ]

# ==================================================
# 4. CALCULATE KPIs
# ==================================================
delivered = filtered[
    filtered["order_status"] == "Delivered"
]
cancelled = filtered[
    filtered["order_status"] == "Cancelled"
]

total_orders = len(filtered)
delivered_orders = len(delivered)
cancelled_orders = len(cancelled)

cancellation_rate = (
    cancelled_orders / total_orders * 100
    if total_orders else 0
)

# Revenue excludes negative final amounts
valid_amounts = delivered.loc[
    delivered["final_amount"] >= 0,
    "final_amount"
].dropna()

total_revenue = valid_amounts.sum()
average_order_value = (
    valid_amounts.mean()
    if not valid_amounts.empty else 0
)

average_delivery_time = delivered[
    "delivery_time_min"
].mean()

valid_ratings = delivered.loc[
    delivered["delivery_rating"].between(1, 5),
    "delivery_rating"
]
average_rating = valid_ratings.mean()

average_profit_margin = delivered[
    "profit_margin"
].mean() * 100

# ==================================================
# 5. KPI CARDS
# ==================================================
st.subheader("📊 Business KPIs")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", f"{total_orders:,}")
col2.metric("Delivered Orders", f"{delivered_orders:,}")
col3.metric("Total Revenue", f"₹{total_revenue:,.2f}")
col4.metric("Cancellation Rate", f"{cancellation_rate:.2f}%")

col5, col6, col7, col8 = st.columns(4)

col5.metric(
    "Average Order Value",
    f"₹{average_order_value:,.2f}"
)
col6.metric(
    "Average Delivery Time",
    f"{average_delivery_time:.1f} min"
    if pd.notna(average_delivery_time) else "N/A"
)
col7.metric(
    "Average Delivery Rating",
    f"{average_rating:.2f}/5"
    if pd.notna(average_rating) else "N/A"
)
col8.metric(
    "Average Profit Margin",
    f"{average_profit_margin:.2f}%"
    if pd.notna(average_profit_margin) else "N/A"
)

st.divider()

# ==================================================
# 6. ORDERS BY CITY
# ==================================================
st.subheader("📈 Order Analysis")

left, right = st.columns(2)

with left:
    st.markdown("### Orders by City")

    city_data = (
        filtered.groupby("city")
        .size()
        .reset_index(name="total_orders")
        .sort_values("total_orders", ascending=False)
    )

    if not city_data.empty:
        fig_city = px.bar(
            city_data,
            x="city",
            y="total_orders",
            text="total_orders",
            title="Number of Orders by City",
            labels={
                "city": "City",
                "total_orders": "Total Orders"
            }
        )
        st.plotly_chart(
            fig_city, use_container_width=True
        )
    else:
        st.info("No city data for these filters.")

# ==================================================
# 7. ORDERS BY CUISINE
# ==================================================
with right:
    st.markdown("### Orders by Cuisine")

    cuisine_data = (
        filtered.groupby("cuisine_type")
        .size()
        .reset_index(name="total_orders")
        .sort_values("total_orders", ascending=False)
    )

    if not cuisine_data.empty:
        fig_cuisine = px.pie(
            cuisine_data,
            names="cuisine_type",
            values="total_orders",
            hole=0.4,
            title="Order Share by Cuisine"
        )
        st.plotly_chart(
            fig_cuisine, use_container_width=True
        )
    else:
        st.info("No cuisine data for these filters.")

st.divider()

# ==================================================
# 8. MONTHLY REVENUE
# ==================================================
st.subheader("💰 Monthly Revenue")

monthly_data = delivered.loc[
    delivered["final_amount"] >= 0
].dropna(subset=["order_date", "final_amount"]).copy()

if not monthly_data.empty:
    monthly_data["month"] = (
        monthly_data["order_date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_revenue = (
        monthly_data.groupby("month", as_index=False)
        ["final_amount"].sum()
    )

    fig_revenue = px.line(
        monthly_revenue,
        x="month",
        y="final_amount",
        markers=True,
        title="Revenue from Delivered Orders",
        labels={
            "month": "Month",
            "final_amount": "Revenue (₹)"
        }
    )
    st.plotly_chart(
        fig_revenue, use_container_width=True
    )
else:
    st.info("No monthly revenue data available.")

# ==================================================
# 9. DELIVERY PERFORMANCE
# ==================================================
st.subheader("🚚 Delivery Performance")

delivery_data = delivered.dropna(
    subset=["city", "delivery_time_min"]
)

delivery_city = (
    delivery_data.groupby("city", as_index=False)
    ["delivery_time_min"].mean()
    .sort_values("delivery_time_min", ascending=False)
)

if not delivery_city.empty:
    fig_delivery = px.bar(
        delivery_city,
        x="city",
        y="delivery_time_min",
        text_auto=".1f",
        title="Average Delivery Time by City",
        labels={
            "city": "City",
            "delivery_time_min": "Delivery Time (minutes)"
        }
    )
    st.plotly_chart(
        fig_delivery, use_container_width=True
    )
else:
    st.info("No delivery-time data available.")

st.divider()

# ==================================================
# 10. CANCELLATION ANALYSIS
# ==================================================
st.subheader("❌ Order Cancellation Analysis")

cancelled_data = filtered[
    filtered["order_status"] == "Cancelled"
].copy()

if not cancelled_data.empty:
    left, right = st.columns(2)

    with left:
        st.markdown("### Cancellation Reasons")

        reasons = (
            cancelled_data["cancellation_reason"]
            .fillna("Unknown")
            .replace("", "Unknown")
            .value_counts()
            .rename_axis("reason")
            .reset_index(name="count")
        )

        fig_reasons = px.bar(
            reasons,
            x="reason",
            y="count",
            text="count",
            title="Orders by Cancellation Reason",
            labels={
                "reason": "Cancellation Reason",
                "count": "Cancelled Orders"
            }
        )
        st.plotly_chart(
            fig_reasons, use_container_width=True
        )

    with right:
        st.markdown("### Cancellation Rate by City")

        city_cancel = (
            filtered.groupby("city")
            .agg(
                total_orders=("order_id", "count"),
                cancelled_orders=(
                    "order_status",
                    lambda values: (
                        values == "Cancelled"
                    ).sum()
                )
            )
            .reset_index()
        )

        city_cancel["cancellation_rate"] = (
            city_cancel["cancelled_orders"]
            / city_cancel["total_orders"]
            * 100
        )

        fig_cancel = px.bar(
            city_cancel.sort_values(
                "cancellation_rate", ascending=False
            ),
            x="city",
            y="cancellation_rate",
            text_auto=".2f",
            title="Cancellation Rate by City",
            labels={
                "city": "City",
                "cancellation_rate": "Cancellation Rate (%)"
            }
        )
        st.plotly_chart(
            fig_cancel, use_container_width=True
        )
else:
    st.info("No cancelled orders match these filters.")

# ==================================================
# 11. AUTOMATED BUSINESS INSIGHTS
# ==================================================
st.subheader("💡 Business Insights")

if not filtered.empty:
    city_counts = filtered["city"].value_counts()
    cuisine_counts = filtered["cuisine_type"].value_counts()

    if not city_counts.empty:
        st.write(
            f"📍 **Highest order volume:** "
            f"{city_counts.idxmax()} "
            f"({city_counts.max():,} orders)."
        )

    if not cuisine_counts.empty:
        st.write(
            f"🍽️ **Most popular cuisine:** "
            f"{cuisine_counts.idxmax()} "
            f"({cuisine_counts.max():,} orders)."
        )

    st.write(
        f"📦 **Cancellation rate:** "
        f"{cancellation_rate:.2f}% of filtered orders."
    )

    if pd.notna(average_delivery_time):
        st.write(
            f"🚚 **Average delivery time:** "
            f"{average_delivery_time:.1f} minutes."
        )

    if not cancelled_data.empty:
        reason_counts = (
            cancelled_data["cancellation_reason"]
            .fillna("Unknown")
            .replace("", "Unknown")
            .value_counts()
        )

        if not reason_counts.empty:
            st.write(
                f"⚠️ **Most common cancellation reason:** "
                f"{reason_counts.index[0]} "
                f"({reason_counts.iloc[0]} orders)."
            )
else:
    st.info("No data available for business insights.")

st.divider()

# ==================================================
# 12. DATA PREVIEW AND DOWNLOAD
# ==================================================
st.subheader("📋 Filtered Order Data")

st.write(
    f"Showing {min(len(filtered), 500):,} of "
    f"{len(filtered):,} matching records."
)

st.dataframe(
    filtered.head(500),
    use_container_width=True
)

st.download_button(
    label="⬇️ Download Filtered Data as CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_food_orders.csv",
    mime="text/csv"
)

# ==================================================
# 13. DATA QUALITY NOTICE
# ==================================================
st.warning(
    "Data quality notice: Revenue excludes negative final "
    "amounts. Validate unusual restaurant ratings, financial "
    "values, and cancellation reasons before using these "
    "figures for final business decisions."
)

st.caption(
    "Online Food Delivery Analysis | Python, Pandas, "
    "Plotly and Streamlit"
)
