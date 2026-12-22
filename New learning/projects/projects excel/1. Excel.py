from openpyxl import load_workbook
from pathlib import Path
file_path = Path(__file__).resolve().parent / "Ex_excel.xlsx"
print(file_path)
print(__file__)
sheet_name = "Лист1"
wb = None
try:
    wb = load_workbook(file_path)
    ws = wb[sheet_name]
    variables = {}
    for row in ws.iter_rows():
        # print(row)
        for cell in row:
            print(cell.value)
            print(cell.coordinate)
            variables[cell.coordinate] = cell.value
    print(variables)
# finally выполняется при выходе из try: после успеха и при исключении.
# Если возникла ошибка, после этого блока она продолжит распространяться.
finally:
    if wb is not None:
        wb.close()
