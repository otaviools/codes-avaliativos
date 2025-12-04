# Lista de pessoas com dados fictícios
# A lista de cadastro é composta pela variável pessoas, que corresponde a uma lista de dicionários. 

pessoas = '''
    {"nome": "João Silva", "data_nascimento": "15/04/1985", "telefone": "(11) 91234-5678"},
    {"nome": "Maria Oliveira", "data_nascimento": "22/08/1990", "telefone": "(21) 98765-4321"},
    {"nome": "Carlos Souza", "data_nascimento": "10/12/1978", "telefone": "(31) 91234-5678"},
    {"nome": "Fernanda Lima", "data_nascimento": "05/03/1995", "telefone": "(41) 99876-5432"},
    {"nome": "Pedro Santos", "data_nascimento": "09/06/1982", "telefone": "(51) 91234-5678"},
    {"nome": "Ana Costa", "data_nascimento": "27/11/1988", "telefone": "(61) 98765-4321"},
    {"nome": "Lucas Almeida", "data_nascimento": "13/09/1992", "telefone": "(71) 99876-5432"},
    {"nome": "Paula Mendes", "data_nascimento": "01/01/1987", "telefone": "(81) 91234-5678"},
    {"nome": "Ricardo Araújo", "data_nascimento": "19/07/1984", "telefone": "(91) 98765-4321"},
    {"nome": "Juliana Martins", "data_nascimento": "25/10/1993", "telefone": "(31) 99876-5432"},
    {"nome": "André Ribeiro", "data_nascimento": "02/02/1980", "telefone": "(11) 91234-5678"},
    {"nome": "Camila Fernandes", "data_nascimento": "17/05/1991", "telefone": "(21) 98765-4321"},
    {"nome": "Marcelo Pereira", "data_nascimento": "23/03/1977", "telefone": "(41) 91234-5678"},
    {"nome": "Renata Batista", "data_nascimento": "11/08/1994", "telefone": "(51) 98765-4321"},
    {"nome": "Bruno Carvalho", "data_nascimento": "07/09/1989", "telefone": "(31) 99876-5432"},
    {"nome": "Patrícia Gomes", "data_nascimento": "30/12/1990", "telefone": "(61) 91234-5678"},
    {"nome": "Thiago Barros", "data_nascimento": "04/04/1983", "telefone": "(71) 98765-4321"},
    {"nome": "Fabiana Duarte", "data_nascimento": "20/06/1986", "telefone": "(81) 99876-5432"},
    {"nome": "Gabriel Monteiro", "data_nascimento": "14/11/1995", "telefone": "(91) 91234-5678"},
    {"nome": "Mariana Rocha", "data_nascimento": "28/02/1981", "telefone": "(11) 98765-4321"}
    '''
import re

regex = re.compile(r'([a-zA-Z\sãáéíóú])[a-zA-Z\sãáéíóú]+')
regex_tel = re.compile(r'\([0-9]{2}\)\s[0-9]+[-]([0-9]{4})')

for cadastro in pessoas:
   res = regex.findall(cadastro["nome"])
   reg_sub = regex.sub(r'\1****', cadastro["nome"])
   cadastro['nome'] = reg_sub

   res = regex_tel.findall(cadastro['telefone'])
   reg_sub_tel = regex_tel.sub(r'*****-\1', cadastro['telefone'])
   cadastro["telefone"] = reg_sub_tel

#print(pessoas)

datareGex = re.compile(r"[0-9]{2}[/][0-9]{2}[/]([0-9]{4})")
dataNova = datareGex.sub(r"**\\**\\\1", pessoas)
datareGex.findall(pessoas)
print(dataNova)
