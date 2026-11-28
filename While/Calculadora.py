import os
os.system("cls" if os.name == "nt" else "clear")

opcao = -1

while opcao != 0 :
    print("Bem-vindo à calculadora!")
    print("Escolha uma das operações abaixo:")
    print()
    print("1) Soma")
    print("2) Subtração")
    print("3) Multiplicação")
    print("4) Divisão")
    print("0) Sair")
    print()
    opcao = int(input("Opção: "))
    print()
    while opcao < 0 or opcao > 4 :
        print("Escolha uma opção disponível:")
        opcao = int(input("Opção: "))
        print()
    if opcao == 1 :
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        res = num1 + num2
        print()
        print(f"O resultado da soma é: {res:.2f}")
        print()
    elif opcao == 2 :
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        res = num1 - num2
        print()
        print(f"O resultado da subtração é: {res:.2f}")
        print()
    elif opcao == 3 :
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        res = num1 * num2
        print()
        print(f"O resultado da multiplicação é: {res:.2f}")
        print()
    elif opcao == 4 :
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        if num2 == 0 :
            print()
            print("Não é possível dividir por 0")
            num2 = float(input("Escolha um novo número: "))
        res = num1 / num2
        print()
        print(f"O resultado da divisão é: {res:.2f}")
        print()

    if opcao != 0 :
        continuar = input("Quer continuar no programa? ")

        while continuar != "nao" and continuar != "sim" :
            print()
            print("⚠️  DIGITE SIM OU NÃO ⚠️")
            continuar = input("Quer continuar no programa? ")
        
        if continuar == "nao" :
            opcao = 0

    print()
print("Fim do programa.")