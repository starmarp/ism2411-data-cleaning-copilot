"""
Data cleaning script for sales dataset.
Loads raw CSV, cleans it, fills missing values, removes invalid rows, and exports processed CSV.
"""

import pandas as pd

# Functions

def load_data(file_path: str):
    """
    Load the raw sales CSV into a DataFrame.
    """
    return pd.read_csv(file_path)


def clean_column_names(df):
    """
    Standardize column names:
    - strip leading/trailing spaces
    - lowercase
    - replace spaces with underscores
    """
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df


def handle_missing_values(df):
    """
    Clean numeric columns and fill missing values with median.
    - Strip spaces
    - Convert to float
    - Fill NaNs
    """
    numeric_cols = ['price', 'qty']
    for col in numeric_cols:
        if col in df.columns:
            # Remove spaces and convert to numeric (invalid values become NaN)
            df[col] = pd.to_numeric(df[col].astype(str).str.strip(), errors='coerce')
            # Fill missing values with median
            df[col] = df[col].fillna(df[col].median())
    return df

def remove_invalid_rows(df):
    """Remove rows with negative price or qty"""
    return df[(df['price'] >= 0) & (df['qty'] >= 0)]

# Main pipeline

if __name__ == "__main__":
    # Absolute paths for Thonny
    raw_path = r"C:\Users\clita\Downloads\ism2411-data-cleaning-copilot\data\raw\sales_data_raw.csv"
    cleaned_path = r"C:\Users\clita\Downloads\ism2411-data-cleaning-copilot\data\processed\sales_data_clean.csv"

    # Load, clean, fill missing values, remove invalid rows
    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    # Export cleaned CSV
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete! First rows:")
    print(df_clean.head())
