import os
os.system("cls" if os.name == "nt" else "clear")

#------------------TUPLAS------------------

# tuplas = ()

dataNascimento = (14, 12, 2009)
print(dataNascimento)

# Desempacotar a tupla
dia, mes, ano = dataNascimento

print(f"Você nasceu em {dia}/{mes}/{ano}")

# ------------------DICIONÁRIO------------------

nomes = ["João Pedro", "Thiago", "Gabriel M", "Gabriel P", "Matheus", "Pietro", "Gustavo"] # Lista

# Dicionário
aluno = {"nome": "Gabriel", "idade": 16, "nota": 10} # Chave: valor

alunos = [ # Lista de dicionários
    {"nome": "João Pedro", "idade": 17, "nota": 10},
    {"nome": "Thiago", "idade": 16, "nota": 0},
    {"nome": "Gabriel M", "idade": 17, "nota": 10},
    {"nome": "Gabriel P", "idade": 16, "nota": 1},
    {"nome": "Matheus", "idade": 18, "nota": 8},
    {"nome": "Pietro", "idade": 16, "nota": 9},
    {"nome": "Gustavo", "idade": 17, "nota": 7}
]

print(aluno.get("nome"))
print(aluno.items())

for chave, valor in aluno.items() :
    print(chave, "->", valor)

print()

for i in alunos :
    print(i["nome"])

print()

for i in alunos :
    print(i["nome"], "tirou a nota: ", i["nota"])