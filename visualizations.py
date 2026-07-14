import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_visualizations(csv_file="cleaned_retail_sales.csv", output_dir="visualizations"):
    print("Generating visualizations...")
    os.makedirs(output_dir, exist_ok=True)
    
    # Set style
    sns.set_theme(style="whitegrid")
    plt.rcParams.update({
        'font.size': 11,
        'axes.labelsize': 12,
        'axes.titlesize': 14,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'figure.titlesize': 16
    })
    
    # Load cleaned data
    df = pd.read_csv(csv_file)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')
    
    # ----------------------------------------------------
    # Chart 1: Monthly Sales Trend (Line Chart)
    # ----------------------------------------------------
    monthly_sales = df.groupby('Month')['Total_Amount'].sum().reset_index()
    monthly_sales['Month'] = monthly_sales['Month'].astype(str)
    
    plt.figure(figsize=(12, 6))
    plt.plot(monthly_sales['Month'], monthly_sales['Total_Amount'], marker='o', color='#1d3557', linewidth=2.5, markersize=8)
    plt.title('Monthly Sales Trend (2024 - 2026)', pad=15, fontweight='bold')
    plt.xlabel('Month')
