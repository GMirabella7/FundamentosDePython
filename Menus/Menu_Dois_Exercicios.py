# Criar um menu de opções
#   Escolha uma opção:
#       1) Soma total
#       2) Tabuada

import os
os.system("cls" if os.name == "nt" else "clear")

print("Escolha uma opção:")
print("\t 1) Soma total") # O comando \t cria uma tabulação antes da frase (um espaço TAB)
print("\t 2) Tabuada")
opcao = int(input("Opção: ")) # Captura a opção que o usuário digitar

if opcao == 1 :
    print()
    print("Você escolheu a opção 1")

    total = 0

    for x in range(1, 6):
        num = int(input("Digite um número: "))
        total = total + num

    print(f"Soma total: {total}")

elif opcao == 2:
    print()
    print("Você escolheu a opção 2")

    tabuada = int(input("Digite um número: "))

    print(f"A tabuada do {tabuada} é:")

    for x in range(tabuada, (tabuada*10+1), tabuada):
        print(x)