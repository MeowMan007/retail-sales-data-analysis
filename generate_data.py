import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_raw_dataset(filename="retail_sales_dataset.csv", num_records=52000):
    np.random.seed(42)
    random.seed(42)
    
    categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Sports']
    genders = ['Male', 'Female', 'Non-Binary']
    regions = ['North', 'South', 'East', 'West']
    payments = ['Credit Card', 'PayPal', 'Cash', 'Debit Card']
    
    # Store price distributions per category
    price_ranges = {
        'Electronics': (100.0, 1500.0),
        'Clothing': (15.0, 150.0),
        'Home & Kitchen': (20.0, 400.0),
        'Books': (5.0, 60.0),
        'Sports': (25.0, 600.0)
    }

    start_date = datetime(2024, 1, 1)
    end_date = datetime(2026, 6, 30)
    date_range_days = (end_date - start_date).days

    data = []
    
    for i in range(num_records):
        tx_id = 100000 + i
        # Generate random date
        random_days = random.randint(0, date_range_days)
        tx_date = (start_date + timedelta(days=random_days)).strftime("%Y-%m-%d")
        
        cust_id = f"CUST{random.randint(1000, 9999)}"
        gender = random.choice(genders)
        age = random.randint(18, 80)
        
        category = random.choice(categories)
        min_p, max_p = price_ranges[category]
        unit_price = round(random.uniform(min_p, max_p), 2)
        quantity = random.randint(1, 8)
        
        tax_rate = 0.08
        tax = round(quantity * unit_price * tax_rate, 2)
        total_amount = round(quantity * unit_price + tax, 2)
        
        region = random.choice(regions)
        payment = random.choice(payments)
        rating = float(random.randint(1, 5))
        
        data.append([
            tx_id, tx_date, cust_id, gender, age, 
            category, quantity, unit_price, tax, 
            total_amount, region, payment, rating
        ])
    
    # Convert to DataFrame
    columns = [
        'Transaction_ID', 'Date', 'Customer_ID', 'Gender', 'Age', 
        'Product_Category', 'Quantity', 'Unit_Price', 'Tax', 
        'Total_Amount', 'Region', 'Payment_Method', 'Rating'
    ]
    df = pd.DataFrame(data, columns=columns)
    
    # Inject Artificial Anomalies and Outliers
    
    # 1. Missing values (approx 2% missing in some columns)
    # Age
    missing_age_idx = df.sample(frac=0.015, random_state=10).index
    df.loc[missing_age_idx, 'Age'] = np.nan
    
    # Gender
    missing_gender_idx = df.sample(frac=0.01, random_state=20).index
    df.loc[missing_gender_idx, 'Gender'] = np.nan
    
    # Unit Price (critical)
    missing_price_idx = df.sample(frac=0.005, random_state=30).index
    df.loc[missing_price_idx, 'Unit_Price'] = np.nan
    # Recalculate total amounts for those to ensure consistency later during cleaning
    
    # Rating
    missing_rating_idx = df.sample(frac=0.03, random_state=40).index
    df.loc[missing_rating_idx, 'Rating'] = np.nan
    
    # Payment Method
    missing_pay_idx = df.sample(frac=0.01, random_state=50).index
    df.loc[missing_pay_idx, 'Payment_Method'] = np.nan

    # Date
    missing_date_idx = df.sample(frac=0.002, random_state=60).index
    df.loc[missing_date_idx, 'Date'] = np.nan

    # 2. Outliers
    # Quantity outliers: negative values & extremely high values
    neg_quantity_idx = df.sample(n=100, random_state=70).index
    df.loc[neg_quantity_idx, 'Quantity'] = df.loc[neg_quantity_idx, 'Quantity'] * -1
    
    huge_quantity_idx = df.sample(n=50, random_state=80).index
    df.loc[huge_quantity_idx, 'Quantity'] = np.random.randint(150, 400, size=len(huge_quantity_idx))

    # Unit Price outliers: negative and ultra high price
    neg_price_idx = df.sample(n=50, random_state=90).index
    df.loc[neg_price_idx, 'Unit_Price'] = -25.0
    
    ultra_high_price_idx = df.sample(n=80, random_state=100).index
    df.loc[ultra_high_price_idx, 'Unit_Price'] = df.loc[ultra_high_price_idx, 'Unit_Price'] * 12.0
    
    # Recalculate total amount for consistency or leave incorrect totals as a bug to be cleaned
    # Let's leave some totals incorrect to check if our cleaning recalculates them!
    
    # 3. Invalid rating (ratings like 0 or 25)
    invalid_rating_idx = df.sample(n=30, random_state=110).index
    df.loc[invalid_rating_idx, 'Rating'] = 99.0
    
    # 4. Duplicate rows (exact duplicate transactions)
    # Duplicate 400 rows
    duplicate_rows = df.sample(n=400, random_state=120)
    df = pd.concat([df, duplicate_rows], ignore_index=True)
    
    # Shuffle the dataset
    df = df.sample(frac=1, random_state=130).reset_index(drop=True)
    
    # Save raw dataset
    df.to_csv(filename, index=False)
    print(f"Generated raw dataset: '{filename}' with {len(df)} rows.")
    print(f"Duplicates: {df.duplicated().sum()}")
    print(f"Missing values:\n{df.isnull().sum()}")

if __name__ == "__main__":
    generate_raw_dataset()
