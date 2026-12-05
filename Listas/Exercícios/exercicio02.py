# Peça ao usuário 4 números, guarde numa lista e mostre a soma

import os
os.system("cls" if os.name == "nt" else "clear")

numeros = []

for i in range(4):
    num = float(input(f"Digite o {i+1}° número: "))
    numeros.append(num)

soma = int(sum(numeros))

print(f"A soma dos números é {soma}")