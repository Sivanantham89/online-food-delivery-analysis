
import pandas as pd
from pathlib import Path

# Find the project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Find CSV files in the raw data folder
data_folder = PROJECT_DIR / "data" / "raw"
csv_files = list(data_folder.glob("*.csv"))

if not csv_files:
    print("No CSV file found in data/raw!")
    print("Please copy your downloaded CSV file into that folder.")
else:
    file_path = csv_files[0]

    # Load the dataset
    df = pd.read_csv(file_path)

    print("Dataset loaded successfully!")
    print("\nFile name:", file_path.name)
    print("Dataset shape:", df.shape)

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types and non-null counts:")
    df.info()

    print("\nMissing values in each column:")
    print(df.isnull().sum())
