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
    plt.ylabel('Revenue ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'monthly_sales_trend.png'), dpi=300)
    plt.close()
    print("Generated: monthly_sales_trend.png")
    
    # ----------------------------------------------------
    # Chart 2: Revenue by Product Category (Bar Chart)
    # ----------------------------------------------------
    cat_sales = df.groupby('Product_Category')['Total_Amount'].sum().sort_values(ascending=False).reset_index()
    
    plt.figure(figsize=(10, 6))
    colors = ['#1d3557', '#457b9d', '#a8dadc', '#f1faee', '#e63946'] # Custom professional palette
    # Use seaborn to draw clean bars
    ax = sns.barplot(
        x='Total_Amount', y='Product_Category', data=cat_sales, 
        palette='Blues_r', hue='Product_Category', legend=False
    )
    plt.title('Total Revenue by Product Category', pad=15, fontweight='bold')
    plt.xlabel('Revenue ($)')
    plt.ylabel('Product Category')
    
    # Annotate bar values
    for p in ax.patches:
        width = p.get_width()
        ax.text(width + 200000, p.get_y() + p.get_height()/2, f"${width:,.0f}", 
                va='center', ha='left', fontsize=10, fontweight='bold', color='#264653')
                
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'revenue_by_category.png'), dpi=300)
    plt.close()
    print("Generated: revenue_by_category.png")
    
    # ----------------------------------------------------
