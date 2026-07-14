import pandas as pd
import numpy as np

def clean_dataset(input_file="retail_sales_dataset.csv", output_file="cleaned_retail_sales.csv"):
    print("Starting data cleaning pipeline...")
    
    # 1. Load raw dataset
    df = pd.read_csv(input_file)
    initial_rows = len(df)
    print(f"Loaded raw dataset with {initial_rows} rows.")
    
    # 2. Drop duplicates
    df.drop_duplicates(inplace=True)
    duplicates_removed = initial_rows - len(df)
    print(f"Removed {duplicates_removed} duplicate rows.")
    
    # 3. Handle missing values
    # Date: Drop rows with missing Date
    missing_date_count = df['Date'].isnull().sum()
    df.dropna(subset=['Date'], inplace=True)
    print(f"Dropped {missing_date_count} rows with missing Date.")
    
    # Unit_Price: If unit price is missing but we have Total_Amount and Quantity, we can infer it
    # Total_Amount = Quantity * Unit_Price * 1.08 -> Unit_Price = Total_Amount / (Quantity * 1.08)
    def infer_price(row):
        if pd.isnull(row['Unit_Price']):
            if not pd.isnull(row['Total_Amount']) and not pd.isnull(row['Quantity']) and row['Quantity'] > 0:
                # 8% tax rate
