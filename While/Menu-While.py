import os
os.system("cls" if os.name == "nt" else "clear")

opcao = -1

while opcao != 2 :
    print("Olá")
    print("Escolha uma das opções abaixo:")
    print()
    print("1) Continuar no programa")
    print("2) Sair do programa")
    print()
    opcao = int(input("Opção: "))
    print()

    if opcao != 1 and opcao != 2 :
        while opcao != 1 and opcao != 2 :
            print("Escolha uma opção disponível:")
            opcao = int(input("Opção: "))
            print()