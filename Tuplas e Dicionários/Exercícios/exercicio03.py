# Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone;
# se não existir, mostre "Contato não encontrado"

import os
os.system("cls" if os.name == "nt" else "clear")

agenda = [
    {"nome": "João", "telefone": "(11) 98654-9258"},
    {"nome": "Matheus", "telefone": "(11) 96767-6767"},
    {"nome": "Thiago", "telefone": "(11) 93644-8753"},
]

nome = input("Escreva o nome de um dos seus contatos: ")

for contato in agenda:
    if contato.get("nome") == nome:
        print(f"O telefone de {nome} é: {contato.get("telefone")}")
        break
else:
    print("Contato não encontrado")