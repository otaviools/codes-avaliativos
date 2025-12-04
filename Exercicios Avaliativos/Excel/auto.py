import openpyxl

wb = openpyxl.Workbook()
planilha = wb.active

for linha in range(1, 1001):
  for coluna in range(1, 1000):
    soma = linha + coluna
    planilha.cell(row=linha, column=coluna).value = soma

wb.save('auto.xlsx')
