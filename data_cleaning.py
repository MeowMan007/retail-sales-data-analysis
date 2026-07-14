import pandas as pd
import numpy as np

def clean_dataset(input_file="retail_sales_dataset.csv", output_file="cleaned_retail_sales.csv"):
    print("Starting data cleaning pipeline...")
    
    # 1. Load raw dataset
    df = pd.read_csv(input_file)
    initial_rows = len(df)
    print(f"Loaded raw dataset with {initial_rows} rows.")
