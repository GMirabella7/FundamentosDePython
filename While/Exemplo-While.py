import os
os.system("cls" if os.name == "nt" else "clear")

# x = 0
# while x < 11 :
#     print(f"O valor de X é: {x}")
#     x = x + 1

# x = 10
# while x >= 0 :
#     print(f"O valor de X é: {x}")
#     x = x - 1

continua = "sim"
while continua == "sim" :
    print("Olá")
    continua = input("Continuar com o programa? ")

    if continua != "sim" and continua != "nao" :
        print()
        print("⚠️  DIGITE SIM OU NÃO ⚠️")
        continua = "sim"
    print()