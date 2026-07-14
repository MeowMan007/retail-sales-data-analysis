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
    # Chart 3: Revenue by Region & Category (Grouped Bar Chart)
    # ----------------------------------------------------
    region_cat_sales = df.groupby(['Region', 'Product_Category'])['Total_Amount'].sum().reset_index()
    
    plt.figure(figsize=(12, 7))
    sns.barplot(
        x='Region', y='Total_Amount', hue='Product_Category', data=region_cat_sales,
        palette='viridis'
    )
    plt.title('Revenue by Region and Product Category', pad=15, fontweight='bold')
    plt.xlabel('Region')
    plt.ylabel('Revenue ($)')
    plt.legend(title='Category', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'revenue_by_region_and_category.png'), dpi=300)
    plt.close()
    print("Generated: revenue_by_region_and_category.png")
    
    # ----------------------------------------------------
    # Chart 4: Customer Age Distribution (Histogram)
    # ----------------------------------------------------
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Age'], bins=15, kde=True, color='#457b9d')
    plt.title('Customer Age Distribution', pad=15, fontweight='bold')
    plt.xlabel('Age')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'customer_age_distribution.png'), dpi=300)
    plt.close()
    print("Generated: customer_age_distribution.png")
    
    # ----------------------------------------------------
    # Chart 5: Correlation Heatmap of Numeric Variables
    # ----------------------------------------------------
    plt.figure(figsize=(8, 6))
    numeric_cols = ['Age', 'Quantity', 'Unit_Price', 'Tax', 'Total_Amount', 'Rating']
    corr_matrix = df[numeric_cols].corr()
    
    sns.heatmap(
        corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", 
        linewidths=0.5, annot_kws={"size": 10, "weight": "bold"}
    )
    plt.title('Correlation Heatmap of Transaction Variables', pad=15, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'correlation_heatmap.png'), dpi=300)
    plt.close()
    print("Generated: correlation_heatmap.png")
    
    print("All visualizations generated successfully.")

if __name__ == "__main__":
    generate_visualizations()
