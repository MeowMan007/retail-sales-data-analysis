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
        """,
        "3. Monthly Revenue Trends (Seasonal Demand)": """
            SELECT 
                strftime('%Y-%m', Date) AS Month,
                COUNT(*) AS Transaction_Count,
                SUM(Quantity) AS Total_Products_Sold,
                ROUND(SUM(Total_Amount), 2) AS Total_Revenue
            FROM sales
            GROUP BY Month
            ORDER BY Month ASC;
        """,
        "4. Top 10 Region and Product Category Combinations": """
            SELECT 
                Region,
                Product_Category,
                SUM(Quantity) AS Total_Products_Sold,
                ROUND(SUM(Total_Amount), 2) AS Total_Revenue
            FROM sales
            GROUP BY Region, Product_Category
            ORDER BY Total_Revenue DESC
            LIMIT 10;
        """,
        "5. Payment Method KPIs": """
            SELECT 
                Payment_Method,
                COUNT(*) AS Transaction_Count,
                ROUND(SUM(Total_Amount), 2) AS Total_Revenue,
                ROUND(AVG(Rating), 2) AS Avg_Customer_Rating
            FROM sales
            GROUP BY Payment_Method
            ORDER BY Total_Revenue DESC;
        """
    }
    
    # Execute queries and save report
    report_file = "sql_query_results.txt"
    with open(report_file, "w") as f:
        f.write("RETAIL SALES DATABASE - SQL REPORT\n")
        f.write("=" * 45 + "\n\n")
        
        for name, query in queries.items():
            print(f"Executing: {name}...")
            result_df = pd.read_sql_query(query, conn)
            
            # Print to stdout
            print(f"\n{name}")
            print("-" * len(name))
            print(result_df.to_string(index=False))
            print("\n" + "="*80 + "\n")
            
            # Write to file
            f.write(f"{name}\n")
            f.write("-" * len(name) + "\n")
            f.write(result_df.to_string(index=False) + "\n")
            f.write("\n" + "="*80 + "\n\n")
            
    print(f"SQL queries executed successfully. Results written to '{report_file}'.")
    conn.close()

if __name__ == "__main__":
    run_sql_aggregations()
