import os
os.system("cls" if os.name == "nt" else "clear")

print("Menu:")
print("\t 1) Carro próprio")
print("\t 2) Uber")
print("\t 3) Carona")
opcao = int(input("Opção: "))

if opcao == 1 :
    print()
    print("Você irá com seu próprio carro 🚗")
elif opcao == 2:
    print()
    print("Você irá de Uber 🚗")
elif opcao == 3:
    print()
    print("Você irá de carona 🚗")
else:
    print()
    print("Opção inválida")