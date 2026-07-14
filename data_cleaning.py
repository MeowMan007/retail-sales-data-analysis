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
                return round((row['Total_Amount'] / 1.08) / row['Quantity'], 2)
        return row['Unit_Price']
    
    df['Unit_Price'] = df.apply(infer_price, axis=1)
    
    # If Unit_Price is still missing, fill with category median price
    category_medians = df.groupby('Product_Category')['Unit_Price'].transform('median')
    df['Unit_Price'] = df['Unit_Price'].fillna(category_medians)
    
    # Age: Fill missing age with category median (or overall median) and cast to int
    overall_median_age = df['Age'].median()
    df['Age'] = df['Age'].fillna(overall_median_age).astype(int)
    
    # Gender: Fill missing with 'Unknown'
    df['Gender'] = df['Gender'].fillna('Unknown')
    
    # Payment_Method: Fill missing with most frequent (mode)
    mode_payment = df['Payment_Method'].mode()[0]
    df['Payment_Method'] = df['Payment_Method'].fillna(mode_payment)
    
    # Rating: Fill missing or invalid ratings (e.g. 99.0) with median rating
    median_rating = df[df['Rating'] <= 5]['Rating'].median()
    df.loc[df['Rating'] > 5, 'Rating'] = np.nan
    df.loc[df['Rating'] < 1, 'Rating'] = np.nan
    df['Rating'] = df['Rating'].fillna(median_rating)
    
    # 4. Handle Outliers and Anomalies
    
    # Quantity outliers: 
    # Handle negative quantities by making them positive (assuming they represent returns or entry sign errors, we want positive counts for sales volume, or if they represent negative values, we can clean them)
    # Let's check how many negative quantities:
    neg_quantity_count = (df['Quantity'] < 0).sum()
    df['Quantity'] = df['Quantity'].abs()
    print(f"Corrected {neg_quantity_count} negative quantities to positive values.")
    
    # Drop rows with extremely large quantities (e.g., system glitches above 100)
    extreme_qty_count = (df['Quantity'] > 100).sum()
    df = df[df['Quantity'] <= 100]
    print(f"Dropped {extreme_qty_count} rows with extreme quantity (> 100) outliers.")
    
    # Price outliers:
    # Drop rows with negative Unit Prices
    neg_price_count = (df['Unit_Price'] < 0).sum()
    df = df[df['Unit_Price'] >= 0]
    print(f"Dropped {neg_price_count} rows with negative Unit Prices.")
    
    # Detect and cap/remove abnormally high prices per product category using IQR method
    # Let's compute upper bounds using 3 * IQR to keep high-end items but eliminate errors (e.g. multiplied by 12)
    cleaned_rows_before = len(df)
    for category in df['Product_Category'].unique():
        cat_slice = df[df['Product_Category'] == category]
        q1 = cat_slice['Unit_Price'].quantile(0.25)
        q3 = cat_slice['Unit_Price'].quantile(0.75)
        iqr = q3 - q1
        upper_bound = q3 + 3.0 * iqr
        
        # Identify price anomalies (e.g., clothing item priced at $1500 instead of max $150)
        outliers = df[(df['Product_Category'] == category) & (df['Unit_Price'] > upper_bound)]
        # Cap outlier unit prices to upper bound
        df.loc[(df['Product_Category'] == category) & (df['Unit_Price'] > upper_bound), 'Unit_Price'] = round(upper_bound, 2)
        
    price_outliers_capped = cleaned_rows_before - len(df) + (df['Unit_Price'] == df['Unit_Price']).sum() # (We capped them, so rows count remains same here)
    print(f"Capped extreme price outliers per category using the 3*IQR upper limit.")
    
    # 5. Recalculate Tax and Total Amount for consistency after modifications
    df['Tax'] = (df['Quantity'] * df['Unit_Price'] * 0.08).round(2)
    df['Total_Amount'] = (df['Quantity'] * df['Unit_Price'] + df['Tax']).round(2)
    
    # 6. Format Date and Sort
    df['Date'] = pd.to_datetime(df['Date'])
    df.sort_values(by='Date', inplace=True)
    
    # Reset Index
    df.reset_index(drop=True, inplace=True)
    
    # Save cleaned dataset
    df.to_csv(output_file, index=False)
    final_rows = len(df)
    print(f"Cleaned dataset saved as '{output_file}' with {final_rows} rows.")
    print(f"Total rows removed: {initial_rows - final_rows}")
    print(f"Any remaining nulls: {df.isnull().sum().sum()}")
    
    return df

if __name__ == "__main__":
    clean_dataset()
