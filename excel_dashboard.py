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
        ws_data[f"B{row}"].alignment = Alignment(horizontal="center")
        ws_data[f"D{row}"].alignment = Alignment(horizontal="center")
        ws_data[f"E{row}"].alignment = Alignment(horizontal="center")
        ws_data[f"K{row}"].alignment = Alignment(horizontal="center")
        ws_data[f"L{row}"].alignment = Alignment(horizontal="center")
        ws_data[f"M{row}"].alignment = Alignment(horizontal="center")
        
    # Auto-adjust column widths for Data Sheet
    for col in ws_data.columns:
        max_len = max(len(str(cell.value or '')) for cell in col)
        col_letter = get_column_letter(col[0].column)
        ws_data.column_dimensions[col_letter].width = max(max_len + 3, 12)
        
    # ----------------------------------------------------
    # POPULATE DASHBOARD SHEET
    # ----------------------------------------------------
    print("Structuring Dashboard...")
    
    # 1. Header Banner
    ws_dash.merge_cells("A1:H2")
    title_cell = ws_dash["A1"]
    title_cell.value = "  RETAIL SALES PERFORMANCE DASHBOARD"
    title_cell.font = font_title
    title_cell.fill = navy_fill
    title_cell.alignment = Alignment(horizontal="left", vertical="center")
    
    # 2. KPI Cards Block
    # Structure: We write title in row 4, value in row 5.
    # KPI 1: A4:B4 (title), A5:B5 (value)
    # KPI 2: C4:D4 (title), C5:D5 (value)
    # KPI 3: E4:F4 (title), E5:F5 (value)
    # KPI 4: G4:H4 (title), G5:H5 (value)
    kpis = [
        {"title": "TOTAL REVENUE", "formula": f"=SUM('Cleaned Sales Data'!J2:J{n_rows+1})", "format": "$#,##0.00", "cols": ("A", "B")},
        {"title": "TOTAL TRANSACTIONS", "formula": f"=COUNTA('Cleaned Sales Data'!A2:A{n_rows+1})", "format": "#,##0", "cols": ("C", "D")},
        {"title": "TOTAL PRODUCTS SOLD", "formula": f"=SUM('Cleaned Sales Data'!G2:G{n_rows+1})", "format": "#,##0", "cols": ("E", "F")},
        {"title": "AVERAGE CUSTOMER RATING", "formula": f"=AVERAGE('Cleaned Sales Data'!M2:M{n_rows+1})", "format": "0.00", "cols": ("G", "H")}
    ]
    
    for kpi in kpis:
        c1, c2 = kpi["cols"]
        # Write Title label (row 4)
        lbl_cell = ws_dash[f"{c1}4"]
        lbl_cell.value = kpi["title"]
        lbl_cell.font = font_kpi_lbl
        lbl_cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # Write Value formula (row 5)
        val_cell = ws_dash[f"{c1}5"]
        val_cell.value = kpi["formula"]
        val_cell.font = font_kpi_num
        val_cell.number_format = kpi["format"]
        val_cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # Style cells in range
        col1_idx = openpyxl.utils.column_index_from_string(c1)
        col2_idx = openpyxl.utils.column_index_from_string(c2)
        for col_num in range(col1_idx, col2_idx + 1):
            for row_num in range(4, 6):
                cell = ws_dash.cell(row=row_num, column=col_num)
                cell.fill = ice_blue_fill
                cell.border = thin_border
                
        # Merge row 4 and row 5 separately
        ws_dash.merge_cells(f"{c1}4:{c2}4")
        ws_dash.merge_cells(f"{c1}5:{c2}5")
                
    # 3. Pivot-like Aggregation Tables using Excel Formulas
    # Section Header
    ws_dash["A7"] = "SALES SUMMARY BY CATEGORY & REGION"
    ws_dash["A7"].font = font_section
    
    # Table 1: Category Aggregations
    ws_dash["A9"] = "Product Category"
    ws_dash["B9"] = "Products Sold"
    ws_dash["C9"] = "Revenue"
    
    categories = ['Electronics', 'Sports', 'Home & Kitchen', 'Clothing', 'Books']
    for idx, cat in enumerate(categories):
        r = 10 + idx
        ws_dash[f"A{r}"] = cat
        ws_dash[f"B{r}"] = f"=SUMIF('Cleaned Sales Data'!F$2:F${n_rows+1}, A{r}, 'Cleaned Sales Data'!G$2:G${n_rows+1})"
        ws_dash[f"C{r}"] = f"=SUMIF('Cleaned Sales Data'!F$2:F${n_rows+1}, A{r}, 'Cleaned Sales Data'!J$2:J${n_rows+1})"
    
    # Totals Row
    ws_dash["A15"] = "Total"
    ws_dash["B15"] = "=SUM(B10:B14)"
    ws_dash["C15"] = "=SUM(C10:C14)"
    
    # Table 2: Region Aggregations
    ws_dash["E9"] = "Region"
    ws_dash["F9"] = "Products Sold"
    ws_dash["G9"] = "Revenue"
    
    regions = ['North', 'South', 'East', 'West']
    for idx, reg in enumerate(regions):
        r = 10 + idx
        ws_dash[f"E{r}"] = reg
        ws_dash[f"F{r}"] = f"=SUMIF('Cleaned Sales Data'!K$2:K${n_rows+1}, E{r}, 'Cleaned Sales Data'!G$2:G${n_rows+1})"
        ws_dash[f"G{r}"] = f"=SUMIF('Cleaned Sales Data'!K$2:K${n_rows+1}, E{r}, 'Cleaned Sales Data'!J$2:J${n_rows+1})"
        
    ws_dash["E14"] = "Total"
    ws_dash["F14"] = "=SUM(F10:F13)"
    ws_dash["G14"] = "=SUM(G10:G13)"
    
    # Style Table Headers (Row 9)
    for col_char in ["A", "B", "C", "E", "F", "G"]:
        cell = ws_dash[f"{col_char}9"]
        cell.font = font_header
        cell.fill = navy_fill
        cell.alignment = Alignment(horizontal="center")
        cell.border = thin_border
        
    # Style Rows & Formats
    for r in range(10, 15):
        # Table 1
        ws_dash[f"A{r}"].font = font_regular
        ws_dash[f"B{r}"].font = font_regular
        ws_dash[f"B{r}"].number_format = '#,##0'
        ws_dash[f"B{r}"].alignment = Alignment(horizontal="right")
        ws_dash[f"C{r}"].font = font_regular
        ws_dash[f"C{r}"].number_format = '$#,##0.00'
        ws_dash[f"C{r}"].alignment = Alignment(horizontal="right")
        
        # Table 2 (Regions has 4 items, so r=14 is total row in table 2, but r=14 is data row in table 1)
        if r < 14:
            ws_dash[f"E{r}"].font = font_regular
            ws_dash[f"F{r}"].font = font_regular
            ws_dash[f"F{r}"].number_format = '#,##0'
            ws_dash[f"F{r}"].alignment = Alignment(horizontal="right")
            ws_dash[f"G{r}"].font = font_regular
            ws_dash[f"G{r}"].number_format = '$#,##0.00'
            ws_dash[f"G{r}"].alignment = Alignment(horizontal="right")
            
        for col_char in ["A", "B", "C", "E", "F", "G"]:
            ws_dash[f"{col_char}{r}"].border = thin_border
            
    # Style Totals Rows
    ws_dash["A15"].font = font_bold
    ws_dash["B15"].font = font_bold
    ws_dash["B15"].number_format = '#,##0'
    ws_dash["B15"].alignment = Alignment(horizontal="right")
    ws_dash["C15"].font = font_bold
    ws_dash["C15"].number_format = '$#,##0.00'
    ws_dash["C15"].alignment = Alignment(horizontal="right")
    
    ws_dash["E14"].font = font_bold
    ws_dash["F14"].font = font_bold
    ws_dash["F14"].number_format = '#,##0'
    ws_dash["F14"].alignment = Alignment(horizontal="right")
    ws_dash["G14"].font = font_bold
    ws_dash["G14"].number_format = '$#,##0.00'
    ws_dash["G14"].alignment = Alignment(horizontal="right")
    
    for col_char in ["A", "B", "C"]:
        ws_dash[f"{col_char}15"].border = double_bottom_border
        ws_dash[f"{col_char}15"].fill = soft_gray_fill
    for col_char in ["E", "F", "G"]:
        ws_dash[f"{col_char}14"].border = double_bottom_border
        ws_dash[f"{col_char}14"].fill = soft_gray_fill
        
    # Ensure set column widths on dashboard
    ws_dash.column_dimensions["A"].width = 22
    ws_dash.column_dimensions["B"].width = 16
    ws_dash.column_dimensions["C"].width = 18
    ws_dash.column_dimensions["D"].width = 5
    ws_dash.column_dimensions["E"].width = 18
    ws_dash.column_dimensions["F"].width = 16
    ws_dash.column_dimensions["G"].width = 18
    ws_dash.column_dimensions["H"].width = 18
    
    # 4. Insert Visualization Charts directly into Dashboard Sheet
    image_paths = [
        ("visualizations/monthly_sales_trend.png", "A17"),
        ("visualizations/revenue_by_category.png", "A39")
    ]
    
    for path, cell_loc in image_paths:
        if os.path.exists(path):
            img = OpenpyxlImage(path)
            # Resize image to fit nicely in Excel dashboard (0.55 scale)
            img.width = int(img.width * 0.55)
            img.height = int(img.height * 0.55)
            ws_dash.add_image(img, cell_loc)
            print(f"Embedded chart '{path}' at cell {cell_loc}")
        else:
            print(f"Warning: Chart not found at '{path}'")
            
    # Save spreadsheet
    wb.save(output_excel)
    print(f"Excel dashboard successfully created: '{output_excel}'")

if __name__ == "__main__":
    create_excel_dashboard()
