
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from getpass import getpass
from urllib.parse import quote_plus

PROJECT_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = (
    PROJECT_DIR / "data" / "processed"
    / "cleaned_food_delivery.csv"
)

if not CSV_PATH.exists():
    raise FileNotFoundError(
        f"CSV file not found: {CSV_PATH}"
    )

# Read the cleaned CSV
df = pd.read_csv(CSV_PATH)

# Convert date strings to MySQL-compatible dates
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="raise"
).dt.date

# Enter your MySQL credentials privately in the terminal
username = input("MySQL username [root]: ").strip() or "root"
password = getpass("MySQL password: ")

password_encoded = quote_plus(password)

engine = create_engine(
    f"mysql+pymysql://{username}:{password_encoded}"
    "@localhost:3306/food_delivery_db"
)

try:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    print("MySQL connection successful!")

    # Check whether data is already imported
    with engine.connect() as connection:
        existing_count = connection.execute(
            text("SELECT COUNT(*) FROM food_orders")
        ).scalar_one()

    if existing_count > 0:
        print(
            f"Table already contains {existing_count} rows."
        )
        print("Import skipped to avoid duplicate records.")
    else:
        df.to_sql(
            name="food_orders",
            con=engine,
            if_exists="append",
            index=False,
            chunksize=1000,
            method="multi"
        )

        print(f"Imported {len(df)} rows successfully!")

    with engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM food_orders")
        ).scalar_one()

    print("Rows currently in MySQL:", count)

finally:
    engine.dispose()
