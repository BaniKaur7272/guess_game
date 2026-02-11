import openpyxl as xl
from openpyxl.chart import BarChart,Reference

wb = xl.load_workbook('Book1.xlsx')
sheet=wb['Sheet1']
for row in range(2, sheet.max_row + 1):
    # add row+1 bcz in range it exclude last value
    cell = sheet.cell(row, 3)
    #  price column
    corrected_price = cell.value * 0.9
    corrected_price_cell = sheet.cell(row, 4)
    corrected_price_cell.value = corrected_price
values = Reference(sheet,
                   min_row=2,
                   max_row=sheet.max_row,
                   min_col=4,
                   max_col=4)
# to add barchart we take last corrected data
chart = BarChart()
chart.add_data(values)
sheet.add_chart(chart,'e2')
# add barchart in last e2 column 2nd row

wb.save('Book2.xlsx')