
import pandas as pd
from pathlib import Path

# Project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_FOLDER = PROJECT_DIR / "data" / "raw"
PROCESSED_FOLDER = PROJECT_DIR / "data" / "processed"

PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)

# Find CSV file
csv_files = list(RAW_FOLDER.glob("*.csv"))

if not csv_files:
    print("Error: No CSV file found in data/raw!")
    raise SystemExit

file_path = csv_files[0]

# Load dataset
df = pd.read_csv(file_path)

print("Original dataset shape:", df.shape)

# 1. Remove duplicate rows
duplicates = df.duplicated().sum()
df = df.drop_duplicates()
print("Duplicate rows removed:", duplicates)

# 2. Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(r"\s+", "_", regex=True)
)

# 3. Clean text columns
for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = df[col].map(
        lambda x: x.strip() if isinstance(x, str) else x
    )

# 4. Convert empty strings to missing values
df = df.replace(r"^\s*$", pd.NA, regex=True)

# 5. Report missing values
print("\nMissing values before filling:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# 6. Fill missing values conservatively
for col in df.columns:
    if df[col].isnull().any():
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            mode = df[col].mode(dropna=True)
            if not mode.empty:
                df[col] = df[col].fillna(mode.iloc[0])

# 7. Save cleaned dataset
output_path = PROCESSED_FOLDER / "cleaned_food_delivery.csv"
df.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", df.shape)
print("Remaining missing values:", df.isnull().sum().sum())
print("Cleaned file saved to:", output_path)
