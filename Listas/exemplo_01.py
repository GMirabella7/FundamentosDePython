# Crie uma lista com 5 frutas. Adicione mais uma no final, remova a segunda e mostre a lista final

import os
os.system("cls" if os.name == "nt" else "clear")

nome = "Nicolas"
nome = "Brenda"

nomes = ["Nicolas", "Brenda", "Eduardo"]
# Cada item da lista representa um índice
# Nicolas = 0
# Brenda = 1
# Eduardo = 2

aleatorio = [1.45, 34, "Teste"] # Dá pra armazenar string, float e int em uma lista só

#--------------------------------------------------------------------------------------------

frutas = ["Maçã", "Banana", "Abóbora", "Tomate", "Morango"]
print(*frutas, sep = ", ")

print(frutas) # Escreve todos os índices da lista
print(frutas[2]) # Escreve somente o índice 2, no caso "Abóbora"
print(f"A fruta do índice 3 é {frutas[3].lower()}") # A função .lower() deixa todas as letras de uma string minúsculas

print(*frutas) # Escreva a lista sem os [] e as vírgulas
print(*frutas, sep = ", ") # A função sep= separa os índices da lista com a string que você escolher

# Adiciona um item no FIM da lista
frutas.append("Pera")
print(*frutas, sep = ", ")

# Adicionar um item em QUALQUER lugar da lista
frutas.insert(0, "Abacaxi")
print(*frutas, sep = ", ")

# Exclui 1 item da lista
frutas.remove("Banana") # Exclui de acordo com o valor
frutas.pop(0) # Exclui de acordo com o índice
print(*frutas, sep = ", ")

# Ordena os itens da lista em ordem alfabética
# Prioriza as letras MAIÚSCULAS
frutas.sort(key=str.lower) # A função key=str.lower  
print(*frutas, sep = ", ")

# Imprimir a quantidade de itens da lista
print(len(frutas))
print(f"Sua lista tem {len(frutas)} itens")

print("--------------------------------------------------------------------------------------")

# Trabalhando com lista e laço
itens_compra = ["Açúcar", "Ketchup", "Roupas", "Carregador"]

print(*itens_compra, sep = ", ")

for item in itens_compra :
    print(f"Comprar {item.lower()}")