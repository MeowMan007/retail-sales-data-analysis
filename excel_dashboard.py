import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image as OpenpyxlImage
import os

def create_excel_dashboard(csv_file="cleaned_retail_sales.csv", output_excel="retail_sales_dashboard.xlsx"):
    print("Creating Excel Dashboard workbook...")
    
    # 1. Load cleaned data
    df = pd.read_csv(csv_file)
    n_rows = len(df)
    
    # 2. Initialize workbook
    wb = openpyxl.Workbook()
    
    # Setup sheets
    ws_dash = wb.active
    ws_dash.title = "Dashboard"
    ws_data = wb.create_sheet(title="Cleaned Sales Data")
    
    # Enable grid lines on Cleaned Sales Data, disable on Dashboard
    ws_data.views.sheetView[0].showGridLines = True
    ws_dash.views.sheetView[0].showGridLines = False
    
    # Colors & Palettes (Sleek Dark Teal/Slate palette)
    navy_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    ice_blue_fill = PatternFill(start_color="DDEBF7", end_color="DDEBF7", fill_type="solid")
    soft_gray_fill = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
