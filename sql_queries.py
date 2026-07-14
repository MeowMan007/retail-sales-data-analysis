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
    
    # Save to SQLite table
    df.to_sql("sales", conn, index=False)
    print("Cleaned sales data successfully loaded to table 'sales' in SQLite.\n")
    
    queries = {
        "1. Revenue and Volume by Region": """
            SELECT 
                Region,
                COUNT(*) AS Transaction_Count,
                SUM(Quantity) AS Total_Products_Sold,
                ROUND(SUM(Total_Amount), 2) AS Total_Revenue,
                ROUND(AVG(Total_Amount), 2) AS Avg_Transaction_Value
            FROM sales
            GROUP BY Region
            ORDER BY Total_Revenue DESC;
        """,
        "2. Revenue and Volume by Product Category": """
            SELECT 
                Product_Category,
                COUNT(*) AS Transaction_Count,
                SUM(Quantity) AS Total_Products_Sold,
                ROUND(SUM(Total_Amount), 2) AS Total_Revenue,
                ROUND(AVG(Total_Amount), 2) AS Avg_Transaction_Value
            FROM sales
            GROUP BY Product_Category
            ORDER BY Total_Revenue DESC;
