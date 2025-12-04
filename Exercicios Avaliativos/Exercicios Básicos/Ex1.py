valor = float(input("Qual o valor da compra ?"))

if valor <= 100:
  print(f"Sem Desconto, total: R${valor}")
if valor >= 101 and valor <=500:
  calc= valor - (valor * (10/100))
  print(f"10% de Desconto, total R${calc}")
if valor >= 501 and valor <=1000:
  calc= valor - (valor * (20/100))
  print(f"20 % de Desconto, total R${calc}")
if valor > 1000:
  calc= valor - (valor * (30/100))
  print(f"30 % de Desconto, total R${calc}")