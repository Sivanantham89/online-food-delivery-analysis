# Online Food Delivery Analysis: Data-Driven Business Insights

## Project Overview

This project analyzes online food delivery order data to identify business trends, understand customer ordering patterns, evaluate delivery performance, and investigate order cancellations.

An interactive dashboard built with Python, Pandas, Plotly, and Streamlit presents key performance indicators (KPIs) and visual insights to support data-driven decision-making.

## Objectives

- Analyze order volume across cities and cuisine types.
- Calculate revenue and average order value.
- Evaluate delivery time and customer delivery ratings.
- Investigate cancellation reasons and cancellation rates.
- Provide interactive filters for exploring order data.
- Present business insights through an interactive dashboard.

## Technologies Used

- **Python** — data analysis and application logic
- **Pandas and NumPy** — data processing and analysis
- **Plotly** — interactive visualizations
- **Streamlit** — interactive dashboard
- **MySQL** — database storage and business queries

## Dataset

The dataset contains approximately 100,000 order records and 25 columns, including:

- Order and customer information
- City, area, and restaurant details
- Cuisine type and order date
- Delivery time and distance
- Order value, discounts, and final amount
- Payment mode and order status
- Cancellation reasons
- Delivery and restaurant ratings
- Profit margin

## Dashboard Features

### KPI Cards

- Total Orders
- Delivered Orders
- Total Revenue
- Cancellation Rate
- Average Order Value
- Average Delivery Time
- Average Delivery Rating
- Average Profit Margin

### Interactive Visualizations

- Orders by City
- Orders by Cuisine
- Monthly Revenue
- Average Delivery Time by City
- Cancellation Reasons
- Cancellation Rate by City

### Interactive Features

- Filter by city, cuisine, and order status
- Filter by order date range
- View filtered order records
- Download filtered data as CSV
- View automatically generated business insights

## Project Structure

```text
online_food_delivery_analysis/
├── data/
│   ├── raw/
│   └── processed/
│       └── cleaned_food_delivery.csv
├── python_code/
├── sql/
│   └── business_queries.sql
├── reports/
├── dashboard/
│   └── app.py
└── README.md
```

## Installation

Install Python dependencies:

```bash
python -m pip install streamlit pandas numpy plotly
```

## Run the Dashboard

Open a terminal in the project root directory and run:

```bash
python -m streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## Data Quality Considerations

The dataset contains some unusual financial values, restaurant ratings outside the expected range, and inconsistent cancellation-reason entries.

Revenue calculations currently exclude negative final amounts. These records and other anomalies should be investigated before final business conclusions are drawn.

## Expected Outcomes

- Better understanding of order distribution by city and cuisine.
- Visibility into revenue and delivery performance.
- Identification of common cancellation reasons.
- Interactive exploration of key business metrics.
- A foundation for data-driven operational improvements.

## Future Enhancements

- Add customer segmentation and repeat-order analysis.
- Analyze delivery delays by distance and peak hours.
- Connect the dashboard directly to MySQL.
- Deploy the dashboard online.
- Add further validated business recommendations.

## Author

Sivanantham Chidambaram

## Project Type

Data Analytics | Exploratory Data Analysis | SQL | Interactive Dashboard
