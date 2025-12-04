import openpyxl as op
import pyautogui as py
import time

wb = op.load_workbook("cadastro.xlsx")
planilha = wb.active

max_row = codAluno

py.hotkey("alt", "tab")
time.sleep(codAluno)

py.hotkey("ctrl", "t")
time.sleep(codAluno)

py.write("https://docs.google.com/forms/d/e/1FAIpQLScTP_YV32FogLx0ER3yS06Mp-FKub6-voRkz1QnAN_WDm_mqA/viewform")
py.press("enter")
time.sleep(codAluno + 2)

for i in range(1, max_row + 1):
   data_nome = planilha.cell(row=i, column=codAluno+1).value
   data_email = planilha.cell(row=i, column=codAluno+2).value
   
   coord_name = py.locateCenterOnScreen(".\\images\\resposta.PNG", confidence=codAluno/(codAluno + 1))
   py.moveTo(coord_name)
   py.click()
   py.write(data_nome)
   time.sleep(codAluno)

   coord_email = py.locateCenterOnScreen(".\\images\\resposta.PNG", confidence=codAluno/(codAluno + 2))
   py.moveTo(coord_email)
   py.click()
   py.write(data_email)
   time.sleep(codAluno)

   coord_enviar = py.locateCenterOnScreen(".\\images\\enviar.PNG", confidence=codAluno/(codAluno + 3))
   py.moveTo(coord_enviar)
   py.click()
   time.sleep(codAluno)  

   coord_enviar_res = py.locateCenterOnScreen(".\\images\\enviar_outra_resposta.PNG", confidence=codAluno/(codAluno + 1))
   py.moveTo(coord_enviar_res)
   py.click()
   time.sleep(codAluno) 