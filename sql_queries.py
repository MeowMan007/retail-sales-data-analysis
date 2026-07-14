import sqlite3
import pandas as pd

def run_sql_aggregations(db_file="retail_sales.db", csv_file="cleaned_retail_sales.csv"):
    print("Initializing SQL Database and loading cleaned data...")
    
    # 1. Connect to SQLite database
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    
    # 2. Load cleaned CSV data
    df = pd.read_csv(csv_file)
    
    # Drop table if exists to ensure clean run
    cursor.execute("DROP TABLE IF EXISTS sales")
