import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
import datetime

def create_excel_report(df, title="Report"):
    """Make Excel file with chart"""
    
    filename = f"report_{datetime.datetime.now().strftime('%H%M%S')}.xlsx"
    
    # Simple Excel export
    try:
        wb = Workbook()
        ws = wb.active
        
        # Add title
        ws['A1'] = title
        
        # Add data
        ws.append([])  # empty row
        for row in [df.columns.tolist()] + df.values.tolist():
            ws.append(row)
        
        # Make chart if possible
        if len(df.columns) >= 2 and len(df) > 0:
            chart = BarChart()
            chart.title = "Chart"
            
            data = Reference(ws, min_col=2, min_row=3, max_row=min(len(df)+3, 18))
            categories = Reference(ws, min_col=1, min_row=4, max_row=min(len(df)+3, 18))
            
            chart.add_data(data)
            chart.set_categories(categories)
            
            ws.add_chart(chart, "E5")
        
        wb.save(filename)
        return filename
        
    except:
        # Fallback to simple export
        df.to_excel(filename, index=False)
        return filename