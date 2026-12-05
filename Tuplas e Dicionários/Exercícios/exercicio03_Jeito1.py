# Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone;
# se não existir, mostre "Contato não encontrado"

import os
os.system("cls" if os.name == "nt" else "clear")

agenda = {
    "João": "(11) 98654-9258",
    "Matheus": "(11) 96767-6767",
    "Thiago": "(11) 93644-8753"
}

nome = input("Escreva o nome de um dos seus contatos: ")

telefone = agenda.get(nome, "Contato não encontrado")

print(f"O telefone de {nome} é: {telefone}")