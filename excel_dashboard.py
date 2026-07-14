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
    
    font_title = Font(name="Calibri", size=16, bold=True, color="FFFFFF")
    font_section = Font(name="Calibri", size=12, bold=True, color="1F4E79")
    font_header = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    font_bold = Font(name="Calibri", size=11, bold=True, color="000000")
    font_kpi_num = Font(name="Calibri", size=16, bold=True, color="1F4E79")
    font_kpi_lbl = Font(name="Calibri", size=9, color="595959", italic=True)
    font_regular = Font(name="Calibri", size=11, color="000000")
    
    thin_border = Border(
        left=Side(style='thin', color='BFBFBF'),
        right=Side(style='thin', color='BFBFBF'),
        top=Side(style='thin', color='BFBFBF'),
        bottom=Side(style='thin', color='BFBFBF')
    )
    
    double_bottom_border = Border(
        top=Side(style='thin', color='BFBFBF'),
        bottom=Side(style='double', color='000000')
    )
    
    # ----------------------------------------------------
    # POPULATE DATA SHEET
    # ----------------------------------------------------
    print("Populating 'Cleaned Sales Data' sheet...")
    # Write headers
    headers = list(df.columns)
    ws_data.append(headers)
    
    # Write rows
    for r in df.itertuples(index=False):
        ws_data.append(list(r))
        
    # Format headers
    for col_num in range(1, len(headers) + 1):
        cell = ws_data.cell(row=1, column=col_num)
        cell.font = font_header
        cell.fill = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Formatting rules for columns
    for row in range(2, n_rows + 2):
        ws_data[f"B{row}"].number_format = 'yyyy-mm-dd'
        ws_data[f"G{row}"].number_format = '#,##0'
        ws_data[f"H{row}"].number_format = '$#,##0.00'
        ws_data[f"I{row}"].number_format = '$#,##0.00'
        ws_data[f"J{row}"].number_format = '$#,##0.00'
        ws_data[f"M{row}"].number_format = '0.0'
        
        # Center alignment
