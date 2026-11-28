import os
os.system("cls" if os.name == "nt" else "clear")

print("Menu:")
print("\t 1) Carro próprio")
print("\t 2) Uber")
print("\t 3) Carona")
print("\t 4) Moto")
print("\t 5) Bicicleta")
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
elif opcao == 4:
    print()
    print("Você irá de moto 🏍️")
elif opcao == 5:
    print()
    print("Você irá de bicicleta 🚲")
else:
    print()
    print("❌ Opção inválida ❌")